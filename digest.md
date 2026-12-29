# 免费 AI 服务每日汇总

日期：2026-12-29
清单条目数：23

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

# 生成式 AI 免费服务清单分析

## 1) 普通开发者今天就能用起来的条目

以下 12 条服务无需信用卡即可立即使用，要么有永久免费额度，要么有完全开源的自托管方案：

| 服务 | 可立即使用原因 |
|------|----------------|
| **Braintrust** | 免费计划每周 1,000 行私有评测数据，无需信用卡 |
| **Comet Opik** | 开源平台，可自行部署或使用 hosted 版，无信用卡门槛 |
| **evalship** | 公开仓库免费，私有仓库免费额度足够个人开发 |
| **Future AGI** | 开源平台，免费额度包含 2K 评测积分和 100K AI网关请求/月 |
| **Langfuse** | “Free forever”永久免费计划，50K 观测/月，无时间限制 |
| **LangWatch** | 免费计划包含所有平台功能，1K 轨迹/月 |
| **Latitude** | 开源 MIT 许可，免费额度 20K 信用/月，30天数据保留 |
| **onomeo** | 免费模型池（60请求/5小时/用户），每日签到获取大模型体验 |
| **OpenRouter** | 直接通过网站使用免费模型，无需注册即可体验基础功能 |
| **Pollinations.AI** | 无需注册或 API key，直接访问图像生成 API |
| **Portkey** | 每月 10,000 次请求免费额度，无需信用卡 |
| **Respan** | 100K 日志、1K 评分等免费额度，明确“无需信用卡” |

## 2) 每条一句话说明免费额度的关键点

- **Arize AX**：免费额度 25K spans/月、1GB ingestion，15天留存，Signal 工具 10  issues/月，无需信用卡。
- **Braintrust**：免费计划每周最多 1,000 条私有评测行数据。
- **Clair**：学生专属免费访问专业工具套装，普通用户有专业套装免费试用。
- **Comet Opik**：开源评测平台，支持跨开发生命周期评测和部署。
- **evalship**：免费额度 1 个私有仓库供 2 使用户使用，每月 250,000 事件，历史记录保留 30 天，公开仓库免费。
- **Future AGI**：免费额度含 50GB 存储、2K 评测积分、每月 100K AI网关请求、1M 文本代理模拟分钟数以及 60 分钟语音模拟，支持无限项目/座位和 BYOK LLM-as-judge。
- **Gonka Broker**：每月 1M+ 免费 token，兼容 OpenAI API 格式，易于集成各类 AI 工具。
- **Langfuse**：永久免费计划含 50K 观测/月，平台所有功能均可用，开源自托管。
- **LangWatch**：免费计划包含全部平台功能，每月 1K 轨迹和 1 个 DSPy 优化器。
- **Latitude**：免费星级计划每月 20K 信用，30天数据保留，无限座位，开源 MIT 协议。
- **Lumenfall.ai**：平台免费使用零 markup，FLUX.1 [schnell] FP8 模型永久免费且使用无限制，需注册账户。
- **Maxim**：免费额度 10K 月度日志，含提示词游乐场、模拟和评测功能，支持 Bring Your Own Key。
- **Mediaworkbench.ai**：免费赠送 100,000 字，可用于 Azure OpenAI、DeepSeek 和 Google Gemini 模型。
- **onomeo**：35 个模型完全免费，每用户 60 请求 / 5 小时（池化至 450 / 5 小时），每日签到可使用 Claude 等大模型，有日限制。
- **OpenRouter**：提供免费模型（DeepSeek R1、V3、Llama 等），但受速率限制，适合自然语言处理开发。
- **Pollinations.AI**：免费图像生成 AI，无需注册或 API key，提供多种集成选项。
- **Portkey**：每月最多发送和记录 10,000 免费请求，无需信用卡。
- **ReportGPT**：平台免费使用，但需要用户自带 API key。
- **Respan**：免费额度含 100K 日志、1K 评分、5 个数据集、2 个评估器和 10 个提示词/月，无需信用卡。
- **telemetry.dev**：免费额度 10,000 spans/月，7天留存，1 项目和 2 个（文本被截断，省略具体细节）。

## 3) 挑 3 个最值得马上试的，各写一句上手命令或链接

1. **Langfuse**（最推荐，开源永久免费）
   > `pip install langfuse` 并将 `LANGFUSE_PUBLIC_KEY` 和 `LANGFUSE_SECRET_KEY` 设置到环境变量，即可在代码中自动追踪 LLM 调用并可视化。

2. **Portkey**（无门槛请求配额）
   > 访问 https://portal.portkey.ai/signup 注册后，使用 `PORTKEY_API_KEY` 即可每月免费发送 10,000 条 LLM 请求并获取完整的 observability 数据。

3. **OpenRouter**（直接体验免费模型，无需注册）
   > 打开 https://openrouter.ai/models?q=free 选择任意标有 "Free" 标签的模型（如 DeepSeek R1），直接在网页中免费体验，无需注册账户即可使用。

---

## 原始清单

- Arize AX — https://arize.com/ — AI observability and evaluation platform that helps teams understand, evaluate, and continuously improve AI agents and applications. Free plan includes unlimited users and evals, 25k spans and 1GB ingestion per month, 15-day retention, and Signal (10 issues per month). No credit card required. Self-hosting open-source option with Arize Phoenix.
- Braintrust — https://www.braintrustdata.com/ — Evals, prompt playground, and data management for Gen AI. Free plan gives upto 1,000 private eval rows/week.
- Clair — https://askclair.ai/ — Clinical AI Reference. Students have free access to the professional tool suite, which includes Open Search, Clinical Summary, Med Review, Drug Interactions, ICD-10 Codes, and Stewardship. Additionally, a free trial for the professional suite is available.
- Comet Opik — https://www.comet.com/site/products/opik/ — Evaluate, test, and ship LLM applications across your dev and production lifecycles. [#opensource](https://github.com/comet-ml/opik/)
- evalship — https://evalship.com — Catches issues in your AI prompts and responses: simple monitoring and evals for shipping AI-powered features daily. Free for 1 private repo for 2 users, 250,000 events a month, 30 days of history. Free for public repos.
- Future AGI — https://futureagi.com — Open-source platform to evaluate, observe, and improve LLM and AI agent apps, with tracing, evals, simulations, and guardrails. Free tier includes 50GB storage, 2K eval credits, 100K AI-gateway requests/month, 1M tokens of text agent simulation and 60 min of voice simulation, plus unlimited projects/seats and BYOK LLM-as-judge at $0 platform cost. [#opensource](https://github.com/future-agi/future-agi)
- Gonka Broker — https://gonkabroker.com/ — OpenAI-compatible API for open-source models served over the decentralized Gonka.ai GPU network. 1M+ free tokens monthly. Easy integration with many AI tools.
- Langfuse — https://langfuse.com/ — Open-source LLM engineering platform that helps teams collaboratively debug, analyze, and iterate on their LLM applications. Free forever plan includes 50k observations per month and all platform features. [#opensource](https://github.com/langfuse/langfuse)
- LangWatch — https://langwatch.ai — A LLMOps platform helping AI teams measure, monitor, and optimize LLM applications for reliability, cost-efficiency, and performance. With a powerful DSPy component, we enable seamless collaboration between engineers and non-technical teams to fine-tune and productionize GenAI products. Free plan includes all platform features, 1k traces/month and 1 workflow DSPy optimizers. [#opensource](https://github.com/langwatch/langwatch)
- Latitude — https://latitude.so — Open-source (MIT) LLM observability and evaluation platform to trace, monitor, and evaluate AI agents in production. Free Starter plan includes 20K credits/month, 30-day data retention, and unlimited seats. [#opensource](https://github.com/latitude-dev/latitude-llm)
- Lumenfall.ai — https://lumenfall.ai/ — AI media gateway providing unified access to leading image generation models via an OpenAI-compatible API. The platform itself is free to use with zero markup and no subscription fee. Inference costs for most models are billed at provider price, but FLUX.1 [schnell] FP8 is offered free forever with unlimited usage for registered users. Built-in failover and provider resilience included.
- Maxim — https://www.getmaxim.ai — An LLM evaluation and observability platform with agent simulation and prompt playground. Free tier offers 10k monthly logs, access to prompt playground, simulations and evaluations via BYOK.
- Mediaworkbench.ai — https://mediaworkbench.ai — MediaWorkbench.ai offers 100,000 free words for Azure OpenAI, DeepSeek, and Google Gemini models, enabling users to access powerful tools for code generation, deep research, and image creation.
- onomeo — https://onomeo.com/ — Onomeo gives you one key for dozens of AI models. Plug it right into tools like Cline, SillyTavern, or Open WebUI using standard OpenAI format. 35 models are completely free (60 requests / 5 hrs per user, pooled at 450 / 5 hrs across all users). Daily check-in credits let you use big models like Claude and GPT, up to a daily limit. Extra credits start at $5/month. We’re in open beta, so expect occasional instability. It’s great for casual use, but not ready to be a daily driver. Feedback is always welcome.
- OpenRouter — https://openrouter.ai/models?q=free — Provides various free AI models including DeepSeek R1, V3, Llama, and Moonshot AI. These models excel in natural language processing and are suitable for diverse development needs. Note that while these models are free to use, they are subject to rate limits. Additionally, OpenRouter offers paid models for more advanced requirements, for instance Claude, OpenAI, Grok, Gemini, and Nova.
- Pollinations.AI — https://pollinations.ai/ — easy-to-use, free image generation AI with free API available. No signups or API keys required, and several option for integrating into a website or workflow. [#opensource](https://github.com/pollinations/pollinations)
- Portkey — https://portkey.ai/ — Control panel for Gen AI apps featuring an observability suite & an AI gateway. Send & log up to 10,000 requests for free every month.
- ReportGPT — https://ReportGPT.app — AI Powered Writing Assistant. The entire platform is free as long as you bring your own API key.
- Respan — https://www.respan.ai/ — LLM observability and gateway with one format for 200+ models. The free plan includes 100,000 logs, 1,000 scores, five datasets, two evaluators and ten prompts per month, with no credit card required.
- telemetry.dev — https://telemetry.dev — Observability for AI/LLM apps built on OpenTelemetry. Traces model calls and tool steps with tokens, cost, latency and errors; send OTLP over HTTP from any language or use the TypeScript SDKs. Free plan includes 10,000 spans/month, 7-day retention, 1 project and 2 seats, no credit card.
- Transcript LOL — https://transcript.lol/ — Converts audio or video to text using AI. Generates summaries and other insights using LLMs. The free tier includes 2 transcriptions per day. You can upload files, record voice notes, or use links from YouTube, Instagram etc. The free version also supports WhatsApp, Telegram and importing files directly from cloud storages - Google Drive, Dropbox, Box and OneDrive. No API key needed. Sign up and ready to use. Also has apps for mobiles, desktops and chromebooks.
- Weflayr — https://weflayr.com/ — Tracks AI cost and margin per customer for LLM apps. The SDK records the calls you make to OpenAI, Anthropic, Google and other providers, and this cost observability is always free. The OpenAI-compatible gateway is also free when you use your own provider API keys.
- Zenable — https://zenable.io — Instantly auto-fix outputs from tools like Cursor, Windsurf, and Copilot to meet your company's quality and compliance standards using guardrails built with Policy as Code. The free tier includes 100 tools calls per day to the MCP server and 25 free automated pull request reviews per day via the GitHub App.