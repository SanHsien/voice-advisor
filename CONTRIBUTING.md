# Contributing

本 repo 是 [`kevintsai1202/voice-advisor`](https://github.com/kevintsai1202/voice-advisor) 的單一維護者 fork（`SanHsien/voice-advisor`）。

## 維護方式

- 變更從最新 `origin/main` 建立 worktree 與分支，通過 [`tools/dev_check.ps1`](tools/dev_check.ps1) 後以 fast-forward 併回 `main` 推送。
- 除非維護者在當次對話明確要求，本 fork 不會對 `kevintsai1202/voice-advisor` 開設 PR。詳見 [`FORK.md`](FORK.md)。
- 外部 PR 若針對本 fork 維護架構，維護者會在審閱完整 diff 與 CI 結果後決定是否合併。

## 問題分類

- **技能本體問題**（`skills/voice-advisor/` 破音字判讀、詞庫、聲學評分邏輯）：多半上游也存在，請先確認原作者 repo 的狀態。
- **本 fork 維護層問題**（`tools/` 檢查腳本、`.github/workflows/`、治理文件）：請在本 repo 開 issue 或 PR。

## 動手前

1. 閱讀 [`AGENTS.md`](AGENTS.md) 與 [`FORK.md`](FORK.md)。
2. 執行 `pwsh -NoProfile -File tools/dev_check.ps1` 確認起點通過。
3. 勿在維護類變更中改動上游產品檔或 `tools/check_upstream_updates.py`、`tools/check_dependency_freshness.py` 正本副本。
