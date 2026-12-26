# Security Policy

## 適用範圍

本 repo 是 [`kevintsai1202/voice-advisor`](https://github.com/kevintsai1202/voice-advisor) 的 `SanHsien` 維護 fork。

- 影響**本 fork**（維護工具、GitHub Actions、治理設定）的安全問題，請透過本 repo 的 Security 分頁私下回報。
- 影響**上游技能本體**（`skills/voice-advisor/`）的漏洞，請一併回報給原作者 `kevintsai1202/voice-advisor`。

## 支援版本

本 fork 追蹤上游 `main` 並直接維護 `origin/main`，請以最新 `main` commit 重現問題。

## 回報方式

請勿針對安全漏洞開啟公開 issue。請使用 GitHub 私下漏洞回報功能：

- 開啟 `SanHsien/voice-advisor` 的 **Security** 分頁 → **Report a vulnerability**。

回報時請附上：受影響的 commit、最小重現步驟，以及觀察到的影響。

## 使用建議

- `va.py loop --synth-cmd` 會以 `subprocess.run(..., shell=False)` 呼叫使用者指定的合成指令；請勿將不可信外部輸入傳入 `--synth-cmd`。
- 不要將任何 TTS API key、token 或憑證寫入 repo 或錯誤庫（`~/.voice-advisor`）。
