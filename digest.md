# 免费 AI 服务每日汇总

日期：2026-12-01
清单条目数：22

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

以下基于提供的清单，从“普通开发者今天即可使用”“免费额度关键点”“最值得尝试的3个服务及上手命令/链接”三个方面回答：

### 1. 普通开发者今天就能用起来的条目
以下标有“Free forever plan/plan”、明确“无需信用卡”且无高额准入门槛的条目：
- **Braintrust** - 免费eval rows/week
- **Comet Opik** - 开源，无信用卡门槛
- **evalship** - 公共仓库免费，私有仓库有额度
- **Future AGI** - 开源，免费额度足够
- **Langfuse** - Free forever plan，所有功能均可用
- **LangWatch** - Free plan 包含所有功能
- **Latitude** - Free Starter plan
- **OpenRouter** - 可直接使用的免费模型
- **Pollinations.AI** - 无需注册，直接使用
- **Portkey** - 免费每月10,000 requests
- **Respan** - Free plan 包含基础指标，无需信用卡
- **telemetry.dev** - Free plan 10,000 spans/month，无信用卡

### 2. 每条一句话说明免费额度的关键点
- **Arize AX**：免费每月25k spans、1GB ingestion，保留15天，无需信用卡。
- **Braintrust**：免费每周最多1,000条私有eval rows。
- **Clair**：学生专属免费，专业套件免费试用。
- **Comet Opik**：开源免费，可覆盖dev到production全生命周期。
- **evalship**：免费私有仓库限2用户，每月5,000 events，公共仓库无限制。
- **Future AGI**：免费送50GB存储、2K eval credits/月、100K AI-gateway requests，支持BYOK LLM-as-judge。
- **Gonka Broker**：每月1M+免费 tokens，兼容OpenAI格式，易于集成。
- **Langfuse**：Free forever计划，每月50k observations，功能全。
- **LangWatch**：Free plan每月1k traces，包含DSPy组件用于微调。
- **Latitude**：Free Starter每月20K credits，保留30天数据，无限seat。
- **Lumenfall.ai**：平台免费使用，FLUX.1 [schnell] FP8模型免费永久，无订阅费。
- **Maxim**：免费每月10k logs，提供prompt playground与 simulations，支持BYOK。
- **Mediaworkbench.ai**：免费送100,000 words，覆盖Azure OpenAI、DeepSeek、Google Gemini。
- **onomeo**：35模型完全免费，每用户60 requests/5小时，池化配额450/5小时；每日check-in可用大模型。
- **OpenRouter**：提供DeepSeek R1、V3、Llama等免费模型，有速率限制。
- **Pollinations.AI**：无需注册/API keys的免费图像生成，可直接集成。
- **Portkey**：免费每月10,000 requests，提供observability套件与AI gateway。
- **ReportGPT**：平台免费，但需用户自带API key。
- **Respan**：免费每月100,000 logs、1,000 scores，无需信用卡。
- **telemetry.dev**：免费每月10,000 spans，保留7天，1 project & 2 seats，无信用卡。

### 3. 挑 3 个最值得马上试的，各写一句上手命令或链接
- **Future AGI**（开源+额度高，适合快速搭建评测平台）：
  推荐链接：https://futureagi.com — 免费即得 100K AI-gateway requests/月，可直接使用 `future-agi` 项目的 tracing 与 eval 功能进行 LLM 应用的观测。
- **Portkey**（请求量大，即拿即用）：
  推荐链接：https://portkey.ai/ — 免费每月 10,000 requests，可通过 `import portkey_ai` 快速接入多模型并统一日志记录，无需申请多个 API key。
- **OpenRouter**（直接体验免费模型，无需注册即用）：
  推荐链接：https://openrouter.ai/models?q=free — 直接在页面或代码中使用 `openrouter.ai` 提供的 DeepSeek R1、Llama 等免费模型，无需信用卡即可体验最新的开源模型能力。

---

## 原始清单

- Arize AX — https://arize.com/ — AI observability and evaluation platform that helps teams understand, evaluate, and continuously improve AI agents and applications. Free plan includes unlimited users and evals, 25k spans and 1GB ingestion per month, 15-day retention, and Signal (10 issues per month). No credit card required. Self-hosting open-source option with Arize Phoenix.
- Braintrust — https://www.braintrustdata.com/ — Evals, prompt playground, and data management for Gen AI. Free plan gives upto 1,000 private eval rows/week.
- Clair — https://askclair.ai/ — Clinical AI Reference. Students have free access to the professional tool suite, which includes Open Search, Clinical Summary, Med Review, Drug Interactions, ICD-10 Codes, and Stewardship. Additionally, a free trial for the professional suite is available.
- Comet Opik — https://www.comet.com/site/products/opik/ — Evaluate, test, and ship LLM applications across your dev and production lifecycles. [#opensource](https://github.com/comet-ml/opik/)
- evalship — https://evalship.com — Tests, monitors and optimizes every AI call your product makes, and notifies you when one fails. Free for 1 private repo for 2 users, 5,000 events a month, 30 days of history. Free for public repos.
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