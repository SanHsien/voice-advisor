# 中文旁白影片管線 QA 接入規格與 Windows CUDA 實測

本文件說明如何在獨立虛擬環境使用 `--device auto|cuda|cpu`，檢查既有中文旁白影片產線產生的音檔。檢查不重錄音檔，但會輸出報告，也可能更新本機錯誤庫。

---

## 1. Windows 11 實測：CPU INT8 vs CUDA Float16

- **測試環境**：Windows 11 原生、Python `3.14`、`faster-whisper 1.2.1`、`ctranslate2 4.9.1`、NVIDIA RTX 3060 12GB（`nvidia-cublas-cu12`、`nvidia-cudnn-cu12` 由 `_register_cuda_dlls()` 自動註冊）。
- **測試樣本**：取自 [`tools/holdout.json`](../tools/holdout.json) 前 `8` 組破音字對照句（正確讀音與同音誤讀各 `1` 句，共 `16` 檔 WAV，以本機離線 `Microsoft Hanhan Desktop` 合成，零付費 API 呼叫）。

| 設定 | 模型載入 | `16` 句總耗時 | 單句平均 | 對 CPU `verdict` 一致率 | 平均 `\|Δmargin\|` | 最大 `\|Δmargin\|` | 加速倍率 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `cpu / int8`（`threads=4`） | `8.13 s` | `43.13 s` | `2.70 s` | 基準 | 基準 | 基準 | `1.00×` |
| **`cuda / float16`（預設 `auto`）** | `2.87 s` | **`2.43 s`** | **`0.15 s`** | **`16 / 16`（100%）** | **`0.302`** | `1.160` | **`17.72×`** |
| `cuda / int8_float16` | `1.24 s` | `2.40 s` | `0.15 s` | `16 / 16`（100%） | `0.416` | `1.170` | `17.96×` |

- **選型結論**：預設 `--device auto` 在偵測到 CUDA 時採 `cuda / float16`（與 CPU 裁決 `100%` 一致且 `margin` 漂移小於 `int8_float16`）；若環境無 GPU 或執行期缺少 cuDNN／cuBLAS DLL，自動印出提示並安全回退至 `cpu / int8`。顯式指定 `--device cuda` 時遇缺 GPU 或錯誤則明確報錯（退出碼 `4`），不靜默偽裝成功。

---

## 2. 獨立 venv 與 `VOICE_ADVISOR_HOME` 持久化設定

建議以獨立虛擬環境執行，避免與其他專案的 `av`／`ctranslate2` 版本互相污染，並顯式固定 `VOICE_ADVISOR_HOME` 以保留錯誤庫（`pron-library.json`）：

```powershell
python -m venv .venv-va
.\.venv-va\Scripts\python.exe -m pip install -r skills/voice-advisor/requirements.txt
# 選用：啟用 NVIDIA CUDA 12 DLL（本機無 NVIDIA GPU 可略過）
.\.venv-va\Scripts\python.exe -m pip install nvidia-cublas-cu12 nvidia-cudnn-cu12

$env:VOICE_ADVISOR_HOME = "D:\AgentData\voice-advisor-home"
.\.venv-va\Scripts\python.exe skills/voice-advisor/scripts/va.py doctor
```

---

## 3. 接入 `video-autopilot-kit`／`code-as-video-studio` 的單向 QA 流程

```text
既有旁白腳本 (lines.json)
        │
        ▼ (1) va.py plan --policy minimal（判讀破音字；退出碼 3 先人工確認）
  plan.json ──▶ 既有影片管線合成每句 WAV（<id>.wav）
                        │
                        ▼ (2) va.py check --device auto --out report.json（檢查既有音檔）
        ┌───────────────┴───────────────┐
        ▼                               ▼
   exit 0 (PASS)                exit 1 (FAIL) / exit 2 (REVIEW)
   進入字幕與剪輯合成              由維護者檢視 report.json，僅對失敗句手動重錄或限次修正
```

- **隔離驗收資料**　[`cmd_check`](../skills/voice-advisor/scripts/va.py) 對每句通過的音檔呼叫 [`learn`](../skills/voice-advisor/scripts/va_audio.py)。符合學習條件時會更新 `pron-library.json`，即使其他句子未通過也可能已寫入。重現測試時請使用獨立的 `VOICE_ADVISOR_HOME` 和報告路徑，避免改到正式錯誤庫。
- **付費 TTS**　`check` 不會重新合成音檔。若改用 `va.py loop` 搭配付費雲端 TTS，須先取得維護者當次授權並設定上限，例如 `--max-takes 2`。

---

## 4. 離線 TTS 與角色聲線對照備忘

| 方案／來源 | 定位 | 授權與實務邊界 | 與 `voice-advisor` 之互補關係 |
| --- | --- | --- | --- |
| **Voice Identity vs Voice State 分離**（參考 `@whybuythis01` 角色聲卡做法） | 長期聲線設定與單句語氣拆開管理 | 純方法論原則；原生台灣口音參考開源模型 `mtkresearch/BreezyVoice`（`Apache-2.0`，支援注音校正）與 `OpenFormosa/BlueMagpie-TTS` | 先鎖定角色聲線再以 `voice-advisor` 驗證破音字與波形 |
| **FireVoice**（`fabwaseem/firevoice`） | 本機多模型離線語音工作室 | 軟體本體 `MIT`，但內掛多款模型權重屬**非商用授權**，商案使用前必逐一核對模型條款 | 僅作離線候選合成端，產出 WAV 可直接餵給 `va.py check` |
| **IndexTTS-2.5**（`index-tts/index-tts`） | 零樣本中文語音合成參考 | 商業使用須另行確認專案條款與模型授權邊界 | 同上，作為外部合成候選並由 `va.py check` 統一把關讀音與響度 |

---

## 出處與致謝

- 原始演算法與工具本體來自 [`kevintsai1202/voice-advisor`](https://github.com/kevintsai1202/voice-advisor)（MIT License）。
- 本 fork 僅新增 Windows CUDA DLL 註冊、`--device auto|cuda|cpu` 安全回退機制、對應測試與本整合規格文件。
