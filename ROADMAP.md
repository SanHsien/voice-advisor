# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。
> 現況段是 2026-12-26 的快照，開工前先重查 GitHub。

## 現況
[`kevintsai1202/voice-advisor`](https://github.com/kevintsai1202/voice-advisor) 的 Windows 11 維護 fork，基準上游 SHA `b1e4438ffcf4f73710634f87571f46e221472910`（PR `#0`、Issue `#0`）。已完成艦隊維護骨架（Windows CI、CodeQL、Upstream check、Dependency freshness、Dependabot、治理文件、安全掃描與本機 Windows 驗證閘門）。

## 近期：可以直接動手
| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 無 | 起手維護骨架已於 2026-12-26 補齊；例行工作為每週上游檢查與 Dependabot PR | — | — | [`REVIEW.md`](REVIEW.md)、[`docs/DECISIONS.md`](docs/DECISIONS.md) |

## 中期：等條件成立再做
| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 評估並整合上游新 commit / PR / Issue | `Upstream check` 回報新項目超過 `b1e4438`、PR `#0` 或 Issue `#0` | 逐筆審閱後記錄採納或略過理由於 `docs/DECISIONS.md`，推進 `tools/upstream_baseline.json`，`tools/dev_check.ps1` 與 CI 全綠 | Claude Sonnet | [`docs/UPSTREAM.md`](docs/UPSTREAM.md) |
| 重評 fork 網路去留 | 本線新增上游沒有的獨立功能、決定不再整版同步上游，或上游 repo 刪除 | 依 `repo-fleet-ops` `PLAYBOOK.md` §9 重評並記錄於 `docs/DECISIONS.md` | 維護者 | [`docs/DECISIONS.md`](docs/DECISIONS.md) |

## 刻意不做
| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 在 Linux 或 macOS 上維護測試 CI | 維護者只使用 Windows 11（2026-12-22 艦隊政策） | 產品實際需要部署到 Linux／macOS 主機並有明確驗證需求 |
| 就地修改 canonical 檢查器 | `tools/check_upstream_updates.py` 與 `tools/check_dependency_freshness.py` 由 `repo-fleet-ops` 正本統一維護，改動會造成漂移 | 需修正檢查器行為時，改 `repo-fleet-ops` 正本後再同步 |
| 未經當次同意回貢上游 | 對外邊界規則；本 fork 差異僅為維護骨架 | 維護者在當次對話明確要求提交上游 PR |

## 維護方式
完成或新增工作時於同一個 commit 更新本檔；每週確認 `Upstream check` 與 Dependabot PR；變更推上 `main` 前必跑 `pwsh -NoProfile -File tools/dev_check.ps1`。
