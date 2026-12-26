# AGENTS.md

接手這個 repo 的 agent 先讀這裡，再讀 [`FORK.md`](FORK.md)、[`docs/UPSTREAM.md`](docs/UPSTREAM.md) 與 [`docs/DECISIONS.md`](docs/DECISIONS.md)。

## 這個 repo 是什麼

[`kevintsai1202/voice-advisor`](https://github.com/kevintsai1202/voice-advisor)（MIT License）的 Windows 11 維護 fork。上游為中文（台灣國語）AI 配音破音字把關技能（`skills/voice-advisor/`）；本 fork 負責 Windows-first 維護、自動化測試閘門、依賴與上游追蹤。

本專案 AI 指令檔只放這一份 `AGENTS.md`，不新增 `CLAUDE.md`、`GEMINI.md`。

## 硬性邊界

- **PR、push、release 只指向 `SanHsien/voice-advisor`。** 見 [`.cursor/rules/no-upstream-pr.mdc`](.cursor/rules/no-upstream-pr.mdc)。回貢上游須在當次對話取得維護者明確同意。
- **只維護 Windows 11。** CI 測試只在 `windows-latest` 執行，不加入 macOS 或 Linux 測試 job；上游檔案（含 `tests/linux_smoke.sh`）保留不動以減少同步衝突。
- **開發流程**：從最新 `origin/main` 開 worktree 與分支（預設放在 `D:\AgentData\worktrees\voice-advisor\<任務名>`），閘門全綠後 `merge --ff-only` 回 `main` 再推送。
- **路線圖單一真相源**：後續待辦只寫在 [`ROADMAP.md`](ROADMAP.md)，完成或新增工作時在同一個 commit 更新。
- **不就地修改 canonical 檢查器**：`tools/check_upstream_updates.py` 與 `tools/check_dependency_freshness.py` 是 `SanHsien/repo-fleet-ops` 的正本副本，差異只寫在 `tools/upstream_baseline.json` 與 `tools/dependency-freshness.json`；要改程式須改 `repo-fleet-ops` 正本再同步。
- **不隨意改動上游產品檔**：`skills/voice-advisor/**`、`tests/test_core.py`、`tests/test_audio.py`、`tests/bad_tts.py`、`tests/linux_smoke.sh`、`tools/build_data.py`、`tools/eval.py`、`tools/holdout.json`、`tools/make_holdout.py`、`tools/manual_proxies.json` 追蹤上游，除非為必要修正並登記於 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md) 與 [`docs/DECISIONS.md`](docs/DECISIONS.md)。

## 驗證指令

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
```

包含：Python 編譯檢查、fork 工具 ruff 檢查（`E9,F`）、pytest（上游測試＋fork 合約測試）、維護文件相對連結檢查，以及本機 remote / `gh repo set-default` 確認。

## 相關文件

| 檔案 | 內容 |
| --- | --- |
| [`FORK.md`](FORK.md) | 為什麼 fork、與上游差異表、remote 與環境指引 |
| [`NOTICE.md`](NOTICE.md) | 原作者、授權、資料出處與致謝 |
| [`ROADMAP.md`](ROADMAP.md) | 後續待辦單一真相源 |
| [`REVIEW.md`](REVIEW.md) | 安全掃描與 Windows 覆核紀錄 |
| [`docs/DECISIONS.md`](docs/DECISIONS.md) | 決策紀錄與上游審核結論 |
| [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md) | Windows 開發環境與 CI 對照 |
| [`docs/UPSTREAM.md`](docs/UPSTREAM.md) | 上游同步與水位檢查步驟 |
| [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md) | 與上游實際檔案差異清單 |
