# 上游差異紀錄（DIVERGENCE）

本 fork 截至 2026-12-26 與 `upstream/main`（`b1e4438ffcf4f73710634f87571f46e221472910`）相比，**產品程式碼 0 分歧**。

## 修改的上游檔案

| 檔案 | 修改內容 | 原因 |
| --- | --- | --- |
| `README.md` | 頂部新增語言切換連結與 Fork 資訊區塊，保留上游全文 | 標明來源、授權與維護文件入口 |
| `.gitignore` | 尾端新增 `# Fork maintenance`（`.venv/`、`upstream-review-report.md`、`dependency-freshness-report.md`） | 忽略本地虛擬環境與生成報告 |
| `.gitattributes` | 新增 `*.bat` / `*.cmd` 的 `eol=crlf` | Windows 批次檔行尾保護 |

## 未修改的上游檔案

- `LICENSE`
- `skills/voice-advisor/**`
- `tests/test_core.py`、`tests/test_audio.py`、`tests/bad_tts.py`、`tests/linux_smoke.sh`
- `tools/build_data.py`、`tools/eval.py`、`tools/holdout.json`、`tools/make_holdout.py`、`tools/manual_proxies.json`

## 僅存在於本 fork 的新增檔案

詳見 [`../FORK.md`](../FORK.md)「與上游的差異」表格。
