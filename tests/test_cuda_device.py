"""Fork tests for optional CUDA device resolution, safe CPU fallback, and CLI --device flag."""

from __future__ import annotations

import json
import sys
import types
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent / "skills" / "voice-advisor" / "scripts"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import va  # noqa: E402
import va_audio  # noqa: E402


def test_resolve_device_cpu_always_uses_int8(monkeypatch):
    monkeypatch.setattr(va_audio, "cuda_available", lambda: True)
    assert va_audio.resolve_device("cpu") == ("cpu", "int8")


def test_resolve_device_auto_prefers_cuda_or_falls_back_to_cpu(monkeypatch):
    monkeypatch.setattr(va_audio, "cuda_available", lambda: True)
    assert va_audio.resolve_device("auto") == ("cuda", "float16")
    monkeypatch.setattr(va_audio, "cuda_available", lambda: False)
    assert va_audio.resolve_device("auto") == ("cpu", "int8")


def test_resolve_device_explicit_cuda_errors_without_gpu(monkeypatch):
    monkeypatch.setattr(va_audio, "cuda_available", lambda: False)
    with pytest.raises(RuntimeError, match="CUDA"):
        va_audio.resolve_device("cuda")


def test_resolve_device_rejects_unknown_value():
    with pytest.raises(ValueError, match="--device"):
        va_audio.resolve_device("mps")


def test_register_cuda_dlls_is_idempotent_and_keeps_handles(monkeypatch, tmp_path):
    bin_dir = tmp_path / "nvidia" / "cublas" / "bin"
    bin_dir.mkdir(parents=True)
    handle = object()
    calls = []
    monkeypatch.setattr(va_audio, "_CUDA_DLL_DIRS", set())
    monkeypatch.setattr(va_audio, "_CUDA_DLL_HANDLES", [])
    monkeypatch.setattr(va_audio.site, "getusersitepackages", lambda: str(tmp_path))
    monkeypatch.setattr(va_audio.site, "getsitepackages", lambda: [])
    monkeypatch.setattr(va_audio.os, "add_dll_directory", lambda path: calls.append(path) or handle, raising=False)
    monkeypatch.setenv("PATH", "ORIGINAL")

    assert va_audio._register_cuda_dlls()
    assert va_audio._register_cuda_dlls() == []
    normalized = str(bin_dir.resolve())
    assert calls == [normalized]
    assert va_audio._CUDA_DLL_HANDLES == [handle]
    assert va_audio.os.environ["PATH"].split(va_audio.os.pathsep).count(normalized) == 1


class _DummyTokenizer:
    def token_to_id(self, token: str) -> int:
        return abs(hash(token)) % 1000


class _DummyModel:
    def __init__(self, fail_encode: bool = False):
        self._fail_encode = fail_encode

    def encode(self, _view):
        if self._fail_encode:
            raise RuntimeError("cublas64_12.dll not found")
        return "encoded"


class _DummyFeatureExtractor:
    nb_max_frames = 3000

    def __call__(self, _x):
        import numpy as np

        return np.zeros((80, 100), dtype=np.float32)


def test_whisper_scorer_auto_falls_back_to_cpu_when_cuda_init_fails(monkeypatch, capsys):
    calls: list[tuple[str, str]] = []

    class FakeWhisperModel:
        def __init__(self, model, device, compute_type, cpu_threads=4):
            calls.append((device, compute_type))
            if device == "cuda":
                raise RuntimeError("CUDA runtime error: missing cublas")
            self.hf_tokenizer = _DummyTokenizer()
            self.feature_extractor = _DummyFeatureExtractor()
            self.model = _DummyModel()

    fake_fw = types.SimpleNamespace(WhisperModel=FakeWhisperModel)
    fake_ct2 = types.SimpleNamespace(StorageView=types.SimpleNamespace(from_array=lambda arr: arr))
    monkeypatch.setitem(sys.modules, "faster_whisper", fake_fw)
    monkeypatch.setitem(sys.modules, "ctranslate2", fake_ct2)
    monkeypatch.setattr(va_audio, "cuda_available", lambda: True)

    scorer = va_audio.WhisperScorer(threads=2, device="auto")
    assert scorer.device == "cpu"
    assert scorer.compute_type == "int8"
    assert scorer.fallback_reason and "cublas" in scorer.fallback_reason
    assert calls == [("cuda", "float16"), ("cpu", "int8")]
    assert "自動回退至 CPU int8" in capsys.readouterr().err


def test_whisper_scorer_explicit_cuda_does_not_swallow_runtime_error(monkeypatch):
    class FakeWhisperModel:
        def __init__(self, model, device, compute_type, cpu_threads=4):
            raise RuntimeError("CUDA OOM")

    monkeypatch.setitem(sys.modules, "faster_whisper", types.SimpleNamespace(WhisperModel=FakeWhisperModel))
    monkeypatch.setattr(va_audio, "cuda_available", lambda: True)

    with pytest.raises(RuntimeError, match="CUDA OOM"):
        va_audio.WhisperScorer(threads=2, device="cuda")


def test_cmd_doctor_includes_cuda_fields(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr(va_audio, "cuda_available", lambda: False)
    args = types.SimpleNamespace(home=tmp_path)
    assert va.cmd_doctor(args) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["cuda_available"] is False
    assert payload["recommended_device"] == "cpu"


def test_cli_parses_device_flag_for_check_and_loop(monkeypatch, tmp_path):
    seen: list[str] = []

    def fake_cmd_check(a):
        seen.append(a.device)
        return 0

    def fake_cmd_loop(a):
        seen.append(a.device)
        return 0

    monkeypatch.setattr(va, "cmd_check", fake_cmd_check)
    monkeypatch.setattr(va, "cmd_loop", fake_cmd_loop)

    monkeypatch.setattr(
        sys,
        "argv",
        ["va.py", "check", "--plan", str(tmp_path / "p.json"), "--audio-dir", str(tmp_path), "--out", str(tmp_path / "r.json"), "--device", "cpu"],
    )
    assert va.main() == 0

    monkeypatch.setattr(
        sys,
        "argv",
        ["va.py", "loop", "--plan", str(tmp_path / "p.json"), "--synth-cmd", "echo {text_file} {out}", "--out-dir", str(tmp_path), "--device", "cuda"],
    )
    assert va.main() == 0
    assert seen == ["cpu", "cuda"]
