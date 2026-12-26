## 變更

簡述問題、修正與可觀察結果。

## 類型

- [ ] 維護工具／CI／治理文件
- [ ] 上游同步
- [ ] 測試
- [ ] Bug 修復（請確認是否為 fork 專屬）

## 驗證

- [ ] `pwsh -NoProfile -File tools/dev_check.ps1`
- [ ] `git diff` 未意外改動上游產品檔或 canonical 檢查器
- [ ] 若影響未來待辦，已同步更新 `ROADMAP.md`
- [ ] 無敏感資料、金鑰或憑證

## 上游與相容性

說明是否來自 upstream、有無影響 `tools/upstream_baseline.json` 或 `docs/DIVERGENCE.md`。
