# 審查紀錄（REVIEW）

只保留最新一輪覆核結果與可查證的輸出。

## 2026-12-27：語音分析與音檔對齊例行覆核

- **修正 commit**：`8e06f4fbca4ea2dc65f95d9f5802aa3f4bfddf42`
- **範圍**：`skills/voice-advisor/scripts/va_audio.py`、`va.py` 與對應回歸測試；未使用付費 API、網路、真實使用者輸入或模型下載。
- **已修正**：
  - CUDA DLL 註冊在重複呼叫時會重複 prepend `PATH`，且丟棄 `os.add_dll_directory()` handle；改為大小寫不敏感的 idempotent registry，保留 handle，避免長流程污染與 DLL 搜尋路徑失效。
  - `fix` 遇到只有波形 FAIL 的報告時，原本會輸出「重生」並回 0，但 plan 完全未變；現在明確標記需人工、回 2，且保留 plan。
- **聚焦重現**：修改前的 wave-only FAIL 顯示 `returncode=0`、`payload_unchanged=True`；修改後回歸測試涵蓋實際靜音 WAV 報告與 plan 保持不變。
- **驗證**：
  - `C:\Python314\python.exe -m pytest -q tests/test_audio.py tests/test_cuda_device.py` → `18 passed`。
  - `pwsh -NoProfile -File tools/dev_check.ps1` → `WINDOWS DEV CHECK GREEN`；完整 pytest `66 passed`、ruff、連結與 remote/default 檢查全綠。
  - `git diff --check origin/main` → 無輸出（clean）。
- **未修正／限制**：未發現其他有足夠重現證據、且不需擴大介面的 pronunciation alignment routine bug；Whisper 模型準確度與付費 TTS 仍不在本輪驗收範圍。

## 2026-12-26：首輪 Fork 導入與安全審查

- 上游來源：`https://github.com/kevintsai1202/voice-advisor`（MIT License，`b1e4438ffcf4f73710634f87571f46e221472910`）
- 本 fork：`https://github.com/SanHsien/voice-advisor`

### 1. 靜態安全掃描

1. `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack C:\GitHub\voice-advisor\skills\voice-advisor`
   - 結束碼：`0`
   - 結果：`已掃描 11 個檔案，FAIL 0 項、需人工審查 0 項、未掃描 0 個`
2. `skillspector scan C:\GitHub\voice-advisor\skills\voice-advisor --no-llm`（v2.12.0）
   - 結束碼：`0`
   - 風險分數：`29/100`（`MEDIUM / CAUTION`），Coverage `90.9%`（10 完整、1 部分：`data/polyphones.json` 超過靜態 parser span 限制，實為字典 JSON）
   - 告警項目人工覆核：
     - `AST4`（5 處，`va.py:150,157`、`va_audio.py:28-29,209-210,217`）：皆已實讀確認為 `subprocess.run(list, ...)`，預設 `shell=False`，無字串拼接進 shell。`va.py:145-150` 將 `--synth-cmd` 的文字改寫為暫存檔並以參數替換傳入。
     - `LP3`（`SKILL.md:1` 未宣告 `allowed-tools`）：屬上游檔案，留待上游更新或後續評估。
     - `SC1` / `SC4`（`skills/voice-advisor/requirements.txt` 為範圍宣告 `faster-whisper>=1.2` 與 `numpy`）：屬上游宣告檔，已納入 `tools/dependency-freshness.json` 與 Dependabot 追蹤。
     - `reference_missing`（`SKILL.md:25,34,54`）：為執行期產生的路徑範例，非缺失打包檔。

### 2. Windows 11 原生基線驗證

- 環境：Windows 11，Python `3.14.11`（`.venv`），`pytest-9.2.0`，`ffmpeg` 已安裝。
- `pytest tests`（上游基線，未修改任何產品檔）：`51 passed in 4.65s`（涵蓋 `tests/test_audio.py` 8 項與 `tests/test_core.py` 43 項）。

### 3. 剩餘已知限制

- 完整模式需另外安裝 `faster-whisper` 與下載約 480 MB Whisper-small 模型；本輪 CI 與開發 gate 僅涵蓋輕量／假評分器與 `ffmpeg` 響度測試。
- `skills/voice-advisor/scripts/va.py` 使用 `subprocess.run` 執行呼叫端提供的 `--synth-cmd`，使用時不得傳入不可信的外部輸入（已註記於 `SECURITY.md`）。
