# 決策紀錄（DECISIONS）

## 2026-12-26：建立 Fork 與初始艦隊維護架構

- **來源**：參考 Facebook 貼文（凱文大叔教你寫程式 / 蔡承凱，2026-12-23）介紹之開源技能 `kevintsai1202/voice-advisor`（MIT License）。
- **基準水位**：
  - commit：`b1e4438ffcf4f73710634f87571f46e221472910`
  - PR：`#0`（實查上游 `gh pr list --state all` 為空）
  - Issue：`#0`（實查上游 `gh issue list --state all` 為空）
  - 寫入 `tools/upstream_baseline.json`，`decision_log` 明確設為 `docs/DECISIONS.md`。
- **README 語言策略**：上游 `README.md` 已是繁體中文，因此不更名翻轉；保留完整上游正文，僅在頂部補上語言切換與 Fork 資訊區塊，並新增 `README.en.md` 英文鏡像。
- **CI 平台政策（只維護 Windows）**：依 `repo-fleet-ops` 2026-12-22 政策，測試 CI（`.github/workflows/ci.yml`）僅於 `windows-latest` 執行（Python 3.11 / 3.12 / 3.13）；CodeQL、Upstream check、Dependency freshness 為與平台無關之掃描或查詢，放於 `ubuntu-latest` 且不含任何測試步驟。保留上游 `tests/linux_smoke.sh` 不刪除，避免同步衝突。
- **檢查器正本化**：原樣複製 `repo-fleet-ops` 的 `tools/canonical/check_upstream_updates.py` 與 `tools/canonical/check_dependency_freshness.py`，不就地修改。
- **Fork 網路評估**：維持 fork（屬維護層 fork，產品碼 0 分歧，僅補齊治理與 Windows 驗證骨架）。觸發重評條件：本線新增上游沒有的獨立功能、決定不再整版整合上游，或上游 repo 被刪除。
- **依賴宣告下限**：`requirements-dev.txt` 依 2026-12-26 PyPI 實查最新版本（`pytest 9.2.0`、`ruff 0.17.8`、`numpy 2.5.5`）設為 `pytest>=9`、`ruff>=0.17`、`numpy>=2`；上游 `skills/voice-advisor/requirements.txt`（`faster-whisper>=1.2`、`numpy`）原樣保留（PyPI 現行 `faster-whisper 1.2.1`）。
- **CodeQL**：語言矩陣設為 `python`（符合實際程式碼），`analyze` 步驟帶 `upload: ${{ github.actor != 'dependabot[bot]' }}`，避免 Dependabot PR 因唯讀 token 必然失敗。
- **Dependabot 安全設定**：於 fork 建立後透過 API 開啟 `vulnerability-alerts` 與 `automated-security-fixes`。

## 2026-12-27：新增可選 CUDA 推論（`--device auto|cuda|cpu`）與影片管線只讀 QA 規格

- **動機**：上游 `va_audio.py` 寫死 `device="cpu", compute_type="int8"`；於 Windows 11 本機搭配 RTX 3060 實測 `16` 句 `holdout.json` 對照音檔，`cuda/float16` 耗時由 `43.13 s`（`2.70 s/句`）降至 `2.43 s`（`0.15 s/句`，加速 `17.72×`），裁決一致率 `16/16`（平均 `|Δmargin|=0.302`，低於 `int8_float16` 的 `0.416`）。
- **設計取捨**：
  - 保留預設向後相容：`WhisperScorer(threads)` 與 `make_scorer(threads)` 維持原有位置參數介面，預設 `device="auto"`；無 GPU 或執行期缺少 cuDNN／cuBLAS DLL 時於 `auto` 模式印出警告並安全回退 `cpu/int8`，顯式 `--device cuda` 則明確報錯不吞例外。
  - 上游測試檔 `tests/test_audio.py` 保持零修改，新增本 fork 專屬測試 `tests/test_cuda_device.py` 與文件 `docs/VIDEO_PIPELINE_QA.md`，並同步登記於 `docs/DIVERGENCE.md`。
  - 是否回貢上游仍遵循「須經維護者當次同意」原則，本輪僅推送至 `SanHsien/voice-advisor`。

## 2026-12-27 語音分析修正

`8e06f4f` 保留 Windows DLL 目錄控制代碼並避免重複註冊。單靠改字無法修好波形，因此 `fix` 在波形失敗時保留原句，提示人工確認並回傳 2。驗收詳見 [覆核紀錄](../REVIEW.md)。

## 2026-12-30：減少不必要的 Actions 執行

維護者有 fork 因為推送時執行太多流程而被 GitHub 停用 Actions。本 fork 改為：只改維護紀錄的推送不跑 CI，只改文件的推送不跑 CodeQL。PR、排程與手動執行不變，所以必過檢查不受影響。維護紀錄的連結由推送前的本機檢查把關。

**重審條件**：文件類修改弄壞檢查卻沒被發現時。
