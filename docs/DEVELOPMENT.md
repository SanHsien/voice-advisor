# Windows 開發環境與驗證（DEVELOPMENT）

## 環境需求

- Windows 11 + PowerShell 7（`pwsh`）
- Python 3.11 以上
- `ffmpeg`（`tests/test_audio.py` 的響度正規化測試會實跑 `ffmpeg`）
- `git` 與已登入的 `gh`

## 初次設定

```powershell
git clone https://github.com/SanHsien/voice-advisor.git
cd voice-advisor
git remote add upstream https://github.com/kevintsai1202/voice-advisor.git
gh repo set-default SanHsien/voice-advisor
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

如需在本機實際執行 `voice-advisor` 完整模式（聲學評分驗證破音字），另行安裝：

```powershell
.\.venv\Scripts\python.exe -m pip install -r skills/voice-advisor/requirements.txt
.\.venv\Scripts\python.exe skills/voice-advisor/scripts/va.py doctor
```

## 本機驗證閘門

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
```

執行項目：
1. `python -m compileall -q tools skills/voice-advisor/scripts tests`
2. `python -m ruff check --select E9,F --target-version py311 tools/check_links.py tests/test_fork_tools.py`
3. `python -m pytest tests`（含上游測試與 `tests/test_fork_tools.py`）
4. `python tools/check_links.py`
5. 非 CI 環境檢查 `origin`、`upstream` 與 `gh repo set-default --view`

## GitHub Actions 對照

| Workflow | Runner | 內容 |
| --- | --- | --- |
| `.github/workflows/ci.yml` | `windows-latest` | Python 3.11 / 3.12 / 3.13 矩陣執行 `tools/dev_check.ps1`（自動確認 `ffmpeg`） |
| `.github/workflows/codeql.yml` | `ubuntu-latest` | CodeQL `python`（`security-extended`），Dependabot PR 跳過上傳 |
| `.github/workflows/upstream-check.yml` | `ubuntu-latest` | 每週一檢查上游 commit / PR / issue 三水位（`--strict`） |
| `.github/workflows/dependency-freshness.yml` | `ubuntu-latest` | 每月 1 日檢查 PyPI 與 GitHub Actions 宣告下限與 open Dependabot PRs |
