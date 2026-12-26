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
