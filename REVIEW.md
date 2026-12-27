# 審查紀錄（REVIEW）

只保留最新一輪覆核結果與可查證的輸出。

## 2026-12-27 語音分析與音檔對齊

修正 `8e06f4f15cbd744eeceb1c97b09799278bd62524`。

- Windows 重複探索 CUDA 程式庫時，現在會保留 `os.add_dll_directory()` 的控制代碼，且同一路徑只加入 `PATH` 一次。
- `fix` 對波形檢查失敗的句子保留原計畫，提示重新合成或人工試聽，並回傳退出碼 2。用暫存靜音 WAV 重現了原本誤回 0 的問題。
- 聚焦測試 18 項、完整測試 66 項通過。使用模擬的 CUDA 目錄驗證重複註冊，未測 GPU 推論準確度或付費語音服務。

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
