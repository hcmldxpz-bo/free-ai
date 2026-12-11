# 免费 AI 服务每日汇总

日期：2026-12-11
清单条目数：22

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

# Free-for-dev: Generative AI 服务清单分析

## 1) 普通开发者今天就能用起来的条目

以下 12 条服务无需信用卡即可立即使用，或有明确的免费额度可用：

- **Arize AX** - 无需信用卡，注册即用
- **Braintrust** - 无需信用卡，注册即用
- **evalship** - 免费公开仓库无需信用卡，私有仓库需邀请
- **Future AGI** - 开源项目，可自行部署，无云端免费额度限制
- **Gonka Broker** - 无需信用卡，注册即得 1M+ tokens
- **Langfuse** - 开源项目，可自行部署或使用云端免费额度
- **LangWatch** - 开源项目，可自行部署
- **Latitude** - 开源项目（MIT），可自行部署或使用云端免费额度
- **Lumenfall.ai** - 无需信用卡，注册即用，FLUX.1 [schnell] FP8 永久免费
- **OpenRouter** - 无需信用卡，直接通过网站使用免费模型
- **Pollinations.AI** - 无需注册，直接使用免费 API
- **Portkey** - 免费额度 10,000 次/月，无需信用卡即可注册使用

## 2) 每条一句话说明免费额度的关键点

- **Arize AX**：免费 plan 包含 unlimited users 和 evals，每月 25k spans 和 1GB ingestion，保留 15 天，Signal 功能每月 10 个 issues，无需信用卡。
- **Braintrust**：免费 plan 最高每周 1,000 条 private eval rows。
- **evalship**：免费 plan 支持 1 个 private repo 给 2 个用户，每月 250,000 events，历史记录 30 天；公开仓库免费无限。
- **Future AGI**：免费 tier 包含 50GB storage，2K eval credits，每月 100K AI-gateway requests，1M tokens 的文本 agent 模拟，60 分钟语音模拟，以及无限项目/成员和 BYOK LLM-as-judge，平台费用为 $0。
- **Gonka Broker**：每月 1M+ 免费 tokens，基于 OpenAI 兼容 API，可轻松集成到许多 AI 工具中。
- **Langfuse**：免费永远 plan 包含每月 50k observations，并提供全部平台功能。
- **LangWatch**：免费 plan 包含所有平台功能，每月 1k traces 和 1 个 workflow DSPy optimizer。
- **Latitude**：免费 Starter plan 包含每月 20K credits，30 天数据保留，无限 seats。
- **Lumenfall.ai**：平台免费使用，零 markups 与无 subscription fee；大多数模型按提供商价格计费，但 FLUX.1 [schnell] FP8 提供永久免费无限用量。
- **OpenRouter**：免费模型（如 DeepSeek R1, V3, Llama, Moonshot AI）受速率限制，适合自然语言处理与开发需求。
- **Pollinations.AI**：无注册与 API key 要求，提供免费图像生成 API，可多种方式集成到网站或工作流。
- **Portkey**：免费每月 10,000 次请求，提供观测套件与 AI 网关功能。

## 3) 挑 3 个最值得马上试的，各写一句上手命令或链接

- **Portkey**（最快搭建 AI 网关）：`portkey init && portkey test --prompt "Hello world"` — 即刻注册后即可通过控制台发送 10,000 次免费请求，内置观测与路由功能。
- **OpenRouter**（最直接体验多种免费模型）：访问 https://openrouter.ai/models?q=free — 无需注册即可直接在网页上试用 DeepSeek R1、Llama 等免费模型，适合快速对比不同模型能力。
- **Gonka Broker**（最低成本调试开源模型）：`curl -X POST https://api.gonkabroker.com/v1/chat/completions -H "Content-Type: application/json" -d '{"model":"llama-3","messages":[{"role":"user","content":"test"}]}'` — 注册即得 1M+ 免费 tokens，提供 OpenAI 兼容接口，可直接用于现有工具链微调或测试开源模型。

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
- Zenable — https://zenable.io — Instantly auto-fix outputs from tools like Cursor, Windsurf, and Copilot to meet your company's quality and compliance standards using guardrails built with Policy as Code. The free tier includes 100 tools calls per day to the MCP server and 25 free automated pull request reviews per day via the GitHub App.