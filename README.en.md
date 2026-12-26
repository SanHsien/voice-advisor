# English · [繁體中文](README.md)

# voice-advisor: Chinese (Taiwan Mandarin) TTS Pronunciation Guard

> Maintained Windows 11 fork of [`kevintsai1202/voice-advisor`](https://github.com/kevintsai1202/voice-advisor) (MIT License, Copyright (c) 2026 Kevin Tsai).
> Fork documentation: [FORK.md](FORK.md) · [NOTICE.md](NOTICE.md) · [ROADMAP.md](ROADMAP.md) · [DECISIONS](docs/DECISIONS.md) · [DEVELOPMENT](docs/DEVELOPMENT.md) · [UPSTREAM](docs/UPSTREAM.md)

A skill that helps AI agents (Muse, Claude Code, etc.) pronounce Chinese polyphonic characters correctly when generating voiceovers.

Checking TTS output with Whisper transcription misses mispronunciations because ASR auto-corrects homophones into plausible text. `voice-advisor` uses acoustic scoring to compare which pronunciation the audio actually resembles.

## How It Works

1. **Pre-synthesis**: Disambiguates 134 polyphonic characters using a Taiwan Mandarin lexicon; leaves ambiguous cases for the agent to resolve from context, then rewrites text so TTS reads it correctly while keeping original text for subtitles.
2. **Post-synthesis**: Scores each target character acoustically and checks waveform defects (clipping, cut-off, silence, long pauses, abnormal speech rate).
3. **Auto-fix**: Substitutes homophones (and phoneme tags for Fish Audio), re-synthesizes, and records per-voice corrections.

Supports Fish Audio, Azure (SSML `<sub alias>`), and plain-text engines (Edge, OpenAI, Gemini).

## Modes

| Mode | Requirements | Capabilities |
| --- | --- | --- |
| Full | Python 3.11+, `ffmpeg`, `faster-whisper` (~480 MB model download on first check) | Rewrite, acoustic verification, auto-fix |
| Light | Python 3.11+ (`numpy` required for waveform checks) | Pre-synthesis rewrite only; readings reported as `UNVERIFIED` |

## Windows Development & Verification

```powershell
git clone https://github.com/SanHsien/voice-advisor.git
cd voice-advisor
gh repo set-default SanHsien/voice-advisor
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
pwsh -NoProfile -File tools/dev_check.ps1
```

See [skills/voice-advisor/SKILL.md](skills/voice-advisor/SKILL.md) for usage instructions and [skills/voice-advisor/references/method.md](skills/voice-advisor/references/method.md) for methodology.

## License

MIT License. Homophone tables are derived from [g2pW](https://github.com/GitYCC/g2pW), [pypinyin](https://github.com/mozillazg/python-pinyin), and [jieba](https://github.com/fxsjy/jieba).
