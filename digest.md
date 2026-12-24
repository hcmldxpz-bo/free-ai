# 免费 AI 服务每日汇总

日期：2026-12-24
清单条目数：23

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

# 免费开发者可立即使用的生成式AI服务清单

根据 Free-for-dev 仓库中提供的信息，以下是普通开发者今天就能直接使用的服务，以及每条的关键免费额度说明：

## 可直接使用的服务

| 服务 | 关键免费额度 |
|------|-------------|
| **Braintrust** | 免费计划每周最多 1,000 条私有评估行 |
| **Comet Opik** | 开源 LLM 应用评估、测试和部署工具 |
| **evalship** | 1 个私有仓库供 2 位用户使用，每月 250,000 次事件，30 天历史记录 |
| **Future AGI** | 免费额度包含 50GB 存储空间、2,000 次评估积分、每月 100,000 次 AI 网关请求、100 万文本代理模拟分钟数以及 60 分钟语音模拟时间，同时支持无限项目/座位 |
| **Langfuse** | 免费永久计划每月 50,000 次观测记录，拥有全部平台功能 |
| **LangWatch** | 免费计划每月 1,000 条追踪 + 1 个工作流 DSPy 优化器，所有平台功能均可用 |
| **Latitude** | 免费入门计划每月 20,000 积分，30 天数据保留，无限座位 |
| **OpenRouter** | 提供包括 DeepSeek R1、V3、Llama 和 Moonshot AI 在内的多种免费 AI 模型（需注意速率限制） |
| **Pollinations.AI** | 免费图像生成 AI，提供免费 API，无需注册或 API 密钥 |
| **Portkey** | 每月免费发送和记录 10,000 次请求 |
| **Respan** | 免费计划每月 100,000 条日志、1,000 次评分、5 个数据集、2 个评估器和 10 条提示词，无需信用卡 |
| **telemetry.dev** | 免费计划每月 10,000 条追踪 Span，7 天保留期，1 个项目和 2 个海绵（文本似被截断，推测为 2 秒或类似限制） |

## 最值得马上试用的 3 个服务

### 1. Portkey
**上手命令/链接**：`python -c "import portkey; print(portkey.list_models())"` 或访问 https://portkey.ai/
**一句话说明**：每月免费发送和记录 10,000 个请求，无需信用卡，是管理和监控生成式 AI 应用的即开即用 gateway。

### 2. Langfuse
**上手命令/链接**：`pip install langfuse` 并配置 `LANGFUSE_SECRET_KEY` 后即可使用 或访问 https://langfuse.com/
**一句话说明**：免费永久计划每月提供 50,000 次观测记录，包含全部平台功能，是开源的 LLM 工程平台，适合调试和分析 LLM 应用。

### 3. Respan
**上手命令/链接**：获取 API 密钥后即可使用其统一格式接入 200+ 模型 或访问 https://www.respan.ai/
**一句话说明**：免费计划每月包含 100,000 条日志、1,000 次评分以及 5 个数据集、2 个评估器和 10 条提示词，无需信用卡，可统一对接 200+ 个模型。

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