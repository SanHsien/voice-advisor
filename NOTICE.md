# NOTICE

本 repository 是 [`kevintsai1202/voice-advisor`](https://github.com/kevintsai1202/voice-advisor) 的維護 fork。

## 來源與授權

- 原專案：<https://github.com/kevintsai1202/voice-advisor>
- 原作者：Kevin Tsai（凱文大叔教你寫程式）
- 授權條款：MIT License（見 [`LICENSE`](LICENSE)，`Copyright (c) 2026 Kevin Tsai`）
- 上游參考資料出處（依上游 `README.md`）：同音字表由 [g2pW](https://github.com/GitYCC/g2pW)、[pypinyin](https://github.com/mozillazg/python-pinyin) 與 [jieba](https://github.com/fxsjy/jieba) 資料整理而成；聲學評分方法依上游 `references/method.md` 移植自 SubTutor 語音品管與 `tts-pronunciation-check`。

## 本 fork 採用範圍與修改

- 原樣保留上游技能本體（`skills/voice-advisor/`）、測試（`tests/test_core.py`、`tests/test_audio.py`、`tests/bad_tts.py`、`tests/linux_smoke.sh`）與資料建置/評估工具（`tools/build_data.py`、`tools/eval.py`、`tools/holdout.json`、`tools/make_holdout.py`、`tools/manual_proxies.json`）。
- 本 fork（`SanHsien`）新增之維護架構：
  - Windows 11 開發驗證閘門（`tools/dev_check.ps1`、`tests/test_fork_tools.py`）
  - 維護文件連結檢查（`tools/check_links.py`）
  - 上游 commit/PR/issue 三水位追蹤與依賴新鮮度檢查（複製自 `SanHsien/repo-fleet-ops` 正本）
  - GitHub Actions（Windows CI、CodeQL、Upstream check、Dependency freshness）、Dependabot 與治理文件（`AGENTS.md`、`FORK.md`、`docs/`）
  - 英文鏡像 `README.en.md`，並於 `README.md` 頂部補上語言切換與 Fork 資訊區塊

感謝原作者 Kevin Tsai 開源 `voice-advisor` 技能與台灣國語破音字詞庫。
