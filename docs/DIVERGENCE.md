# 上游差異紀錄（DIVERGENCE）

本 fork 截至 2026-12-27 與 `upstream/main`（`b1e4438ffcf4f73710634f87571f46e221472910`）相比，除維護骨架外，另包含 1 項 Windows-first 產品增強（可選 CUDA 推論與安全 CPU 回退）。

## 修改的上游檔案

| 檔案 | 修改內容 | 原因 |
| --- | --- | --- |
| `skills/voice-advisor/scripts/va_audio.py` | 新增 `_register_cuda_dlls()`、`cuda_available()`、`resolve_device()`；`WhisperScorer`／`make_scorer` 支援 `device="auto"\|"cuda"\|"cpu"`，CUDA 失敗於 `auto` 模式安全回退 `cpu/int8`；`8e06f4f` 補上 DLL handle 保留與重複 PATH 防護 | 解除原寫死 CPU INT8 瓶頸，並避免 Windows 長流程重複污染 DLL 搜尋路徑；實測 RTX 3060 加速 `17.72×` 且裁決 `16/16` 一致 |
| `skills/voice-advisor/scripts/va.py` | `check`/`loop` 新增 `--device` 參數（預設 `auto`）；`doctor` 增報 `cuda_available` 與 `recommended_device`；`8e06f4f` 修正 `fix` 對 wave-only FAIL 的退出碼與人工提示 | 讓 CLI 與管線可透明切換並診斷推論裝置，避免輸出與實際未修正狀態不一致 |
| `README.md` | 頂部新增語言切換連結與 Fork 資訊區塊，保留上游全文 | 標明來源、授權與維護文件入口 |
| `.gitignore` | 尾端新增 `# Fork maintenance`（`.venv/`、`upstream-review-report.md`、`dependency-freshness-report.md`） | 忽略本地虛擬環境與生成報告 |
| `.gitattributes` | 新增 `*.bat` / `*.cmd` 的 `eol=crlf` | Windows 批次檔行尾保護 |

## 未修改的上游檔案

- `LICENSE`
- `skills/voice-advisor/scripts/va_core.py`、`skills/voice-advisor/data/**`、`skills/voice-advisor/references/**`、`skills/voice-advisor/SKILL.md`、`skills/voice-advisor/requirements.txt`
- `tests/test_core.py`、`tests/test_audio.py`、`tests/bad_tts.py`、`tests/linux_smoke.sh`
- `tools/build_data.py`、`tools/eval.py`、`tools/holdout.json`、`tools/make_holdout.py`、`tools/manual_proxies.json`

## 僅存在於本 fork 的新增檔案

詳見 [`../FORK.md`](../FORK.md)「與上游的差異」表格（含 `tests/test_cuda_device.py` 與 [`VIDEO_PIPELINE_QA.md`](VIDEO_PIPELINE_QA.md)）。
