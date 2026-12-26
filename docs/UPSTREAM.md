# 上游同步指引（UPSTREAM）

## Remote 設定

```powershell
git remote -v
# origin    https://github.com/SanHsien/voice-advisor.git
# upstream  https://github.com/kevintsai1202/voice-advisor.git
```

## 檢查上游更新

```powershell
python tools/check_upstream_updates.py --strict
```

- 檢查器為 `SanHsien/repo-fleet-ops` 正本副本，勿就地修改；設定位於 [`../tools/upstream_baseline.json`](../tools/upstream_baseline.json)。
- 涵蓋 commit、PR、issue 三個水位（PR 與 issue 一律含已關閉未合併項目）。
- 報告輸出至 `upstream-review-report.md`（已列入 `.gitignore`）。
- 若需檢查上游 PR diff，先確認目前 head SHA，留意是否有隱藏內容或 force-push。

## 同步步驟

1. `git fetch upstream`
2. 逐筆審閱水位之後的 commit、PR 與 issue，將採納／略過結論與觸發條件記在 [`DECISIONS.md`](DECISIONS.md)。
3. 從最新 `origin/main` 建立 worktree，採 `git merge upstream/main`（不 rebase）整合要採納的更新，並留意不帶回非 Windows 測試 CI 或覆蓋 `README.md` 頂部標頭。
4. 更新 [`../tools/upstream_baseline.json`](../tools/upstream_baseline.json) 的水位與 `reviewed_date`。
5. 跑 `pwsh -NoProfile -File tools/dev_check.ps1` 與 `python tools/check_upstream_updates.py --strict` 全綠後併回 `main` 並推送至 `origin`。
