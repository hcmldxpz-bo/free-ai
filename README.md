# free-ai

用 GitHub Actions 白嫖的免费 AI 自动化。

## 工作流

| 文件 | 触发 | 做什么 |
|---|---|---|
| `.github/workflows/daily-ai-digest.yml` | 每天 UTC 01:00（北京时间 09:00） | 抓 `ripienaar/free-for-dev` 的 Generative AI 板块，用 OpenRouter 免费模型生成中文摘要，提交到仓库 `digest.md` |
| `.github/workflows/scheduled-image.yml` | 每天 UTC 22:00（北京时间次日 06:00） | 用 Pollinations 免费接口生一张图，提交到 `out/` |

两个工作流都可以手动触发（Actions 页面 → Run workflow）。

## 配置

需要在仓库 **Settings → Secrets and variables → Actions** 添加：

- `OPENROUTER_API_KEY`：可选。没有它，digest 工作流只同步清单不做 AI 摘要。

## 本地等价脚本

见 `E:\HermesAgent\tools\free-ai\`：

- `or_chat.py` —— OpenRouter 免费模型问答
- `pollinations_image.py` —— 免费生图
- `stt.py` —— faster-whisper 本地转写
