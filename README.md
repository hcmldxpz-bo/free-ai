# free-ai

用 GitHub Actions 白嫖的免费 AI 自动化。

## 工作流

| 文件 | 触发 | 做什么 |
|---|---|---|
| `.github/workflows/daily-ai-digest.yml` | 每天 UTC 01:00（北京时间 09:00） | 抓 `ripienaar/free-for-dev` 的 Generative AI 板块，用 OpenRouter 免费模型生成中文摘要，提交到仓库 `digest.md` |

也可以手动触发：Actions 页面 → Daily AI Digest → Run workflow。

## 配置

仓库已配置好 secret `OPENROUTER_API_KEY`（GitHub Actions secrets）。

摘要引擎优先级（见 `scripts/daily_digest.py`）：

1. `OPENROUTER_API_KEY` 存在 → 用 OpenRouter 免费模型 `nvidia/nemotron-3.5-lightning:free`
2. secret 缺失或调用失败 → 自动回退 Pollinations 文本接口（免 Key）

两种引擎产出的 `digest.md` 都会标注实际使用的引擎。

## 本地等价脚本

见 `E:\HermesAgent\tools\free-ai\`：

- `or_chat.py` —— OpenRouter 免费模型问答
- `pollinations_image.py` —— 免费生图
- `stt.py` —— faster-whisper 本地转写
