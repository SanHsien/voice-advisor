# Fork 維護說明

本 repo fork 自 [`kevintsai1202/voice-advisor`](https://github.com/kevintsai1202/voice-advisor)，沿用 MIT License 與完整 Git 歷史。

## 為什麼維護 fork

- 追蹤與使用 `voice-advisor` 中文（台灣讀音）AI 配音破音字把關技能（支援 Fish Audio、Azure SSML、Edge、OpenAI、Gemini）。
- 採 Windows-first 維護：Windows 11 + PowerShell 為主要開發、驗證與 CI 環境。
- 補齊 `SanHsien/repo-fleet-ops` 艦隊標準維護骨架（Windows 一鍵 gate、上游 commit/PR/issue 三水位追蹤、依賴新鮮度檢查、CodeQL 與 Dependabot）。

**回貢判準**：上游產品本身的 bug 經維護者當次同意後才考慮回貢；本 fork 專屬的治理文件與 Windows 維護工具留在本 fork。

## 與上游的差異

| 項目 | 類型 | 說明 |
| --- | --- | --- |
| `AGENTS.md` | 新增 | 本 fork 的 AI 代理維護單一真相源 |
| `FORK.md` / `NOTICE.md` | 新增 | Fork 說明、原作者與授權致謝 |
| `CONTRIBUTING.md` / `SECURITY.md` | 新增 | 單一維護者貢獻與私下安全回報指引 |
| `REVIEW.md` / `ROADMAP.md` | 新增 | 安全掃描覆核紀錄與路線圖單一真相源 |
| `README.en.md` | 新增 | 英文鏡像 README |
| `README.md` | 微調 | 頂部加入語言切換與 Fork 資訊區塊，保留上游完整正文 |
| `.gitignore` / `.gitattributes` | 微調 | 忽略 `.venv/` 與兩份生成報告；`.bat`/`.cmd` 釘 CRLF |
| `pyproject.toml` / `requirements-dev.txt` | 新增 | ruff/pytest 設定（無 `[project]`/`[build-system]`）與開發工具依賴 |
| `tools/dev_check.ps1` | 新增 | Windows 本機一鍵驗證 gate |
| `tools/check_links.py` | 新增 | 維護文件相對連結檢查 |
| `tools/check_upstream_updates.py` | 新增 | 上游 commit/PR/issue 三水位檢查器（`repo-fleet-ops` 正本副本） |
| `tools/upstream_baseline.json` | 新增 | 上游已審核水位紀錄 |
| `tools/check_dependency_freshness.py` | 新增 | 宣告依賴下限與 GitHub Actions 新鮮度檢查器（正本副本） |
| `tools/dependency-freshness.json` | 新增 | 新鮮度檢查涵蓋的 manifest 清單 |
| `tests/test_fork_tools.py` | 新增 | fork 維護工具與治理檔合約測試 |
| `tests/test_cuda_device.py` | 新增 | `--device auto\|cuda\|cpu` 解析、安全 CPU 回退與 `doctor`/CLI 測試 |
| `skills/voice-advisor/scripts/{va_audio.py,va.py}` | 微調 | 新增 Windows CUDA DLL 註冊、`--device auto\|cuda\|cpu` 與 `doctor` CUDA 診斷欄位（見 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)） |
| `docs/{DECISIONS,DEVELOPMENT,UPSTREAM,DIVERGENCE,VIDEO_PIPELINE_QA}.md` | 新增 | 決策、開發、上游同步、差異與中文旁白管線只讀 QA 規格文件 |
| `.cursor/rules/no-upstream-pr.mdc` | 新增 | 禁止誤對上游開 PR 的規則 |
| `.github/` | 新增 | Windows CI、CodeQL、Upstream check、Dependency freshness、Dependabot、Issue/PR 模板 |

## 分支與 remote

- `origin/main`：`SanHsien/voice-advisor`，主要維護線。
- `upstream/main`：`kevintsai1202/voice-advisor` 原專案，只追蹤、不推送。

不要對 `upstream` 執行 `git push`。同步步驟見 [`docs/UPSTREAM.md`](docs/UPSTREAM.md)。

## Windows 開發環境

```powershell
git clone https://github.com/SanHsien/voice-advisor.git
cd voice-advisor
gh repo set-default SanHsien/voice-advisor
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
pwsh -NoProfile -File tools/dev_check.ps1
```
