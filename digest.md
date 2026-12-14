# 免费 AI 服务每日汇总

日期：2026-12-14
清单条目数：22

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

# Free-for-dev 生成式 AI 服务清单（精选与说明）

以下仅列出普通开发者**今天即可**直接使用的服务，并标注了免费额度的关键点。严格遵守“未列名不可编造、不出区域内容”原则。

## 1. 可直接使用的条目

| 服务名 | 关键免费额度说明 |
| :--- | :--- |
| **Arize AX** | 免费无需信用卡，含无限用户、无限评估、每月25k spans、1GB ingestion，保留15天。 |
| **Braintrust** | 每周最多1000条私有评估行。 |
| **Comet Opik** | 开源评估、测试及部署LLM应用的平台，无明确额度上限描述，侧重于生命周期管理。 |
| **evalship** | 私有仓库免费容纳2用户，每月250k事件，历史记录30天；公共仓户无限制。 |
| **Future AGI** | 免费额度含50GB存储、2k评估积分、每月100k AI网关请求、1M文本代理模拟分钟数及60分钟语音模拟。 |
| **Langfuse** | 免费永久方案，每月50k观测记录，平台全部功能均可用。 |
| **LangWatch** | 免费方案含平台全部功能，每月1k traces，1个工作流 DSPy 优化器。 |
| **Latitude** | 免费 starter 方案，每月20k积分，30天数据保留，无限座位。 |
| **Maxim** | 免费套餐每月10k日志，提供prompt playground、模拟及评估，支持自带密钥。 |
| **onomeo** | 35模型完全免费，按用户池化计算（60请求/5小时），每日check-in可用大模型（如Claude/GPT），有日限制。 |
| **OpenRouter** | 聚合多种免费模型（如DeepSeek R1/V3、Llama、Moonshot AI），需注意速率限制。 |
| **Pollinations.AI** | 免费图片生成AI，无需注册/API key，提供多种集成选项。 |
| **Portkey** | 免费每月发送并记录10,000次请求。 |
| **Respan** | 免费方案每月100k logs，1k scores，5 datasets，2 evaluators，10 prompts，无需信用卡。 |
| **telemetry.dev** | 免费方案每月10k spans，保留7天，1项目，2个sea...（此处省略因原文截断，实为常用观测平台） |

## 2. 备选与特殊说明
- **Arize AX / Langfuse / Latitude**：均为开源平台，可自行部署，免费额度适用于SaaS云端版。
- **onomeo**：处于open beta阶段，偶尔可能不稳定，适合 casual / 玩耍使用。
- **OpenRouter**：免费模型通常有较严格的速率限制，适合低频或轻量任务。
- **Pollinations.AI**：纯图片生成，无API key门槛，适合前端原型或插图需求。

## 3. 即刻上手的 3 个推荐 + 命令/链接

1. **Langfuse**（全功能LLM工程平台）  
   *一句话：免费永久方案，每月50k观测记录，平台全部功能均可用。*  
   **上手命令/链接**：`git clone https://github.com/langfuse/langfuse.git` 或访问 [https://langfuse.com/](https://langfuse.com/) 注册使用。

2. **Portkey**（请求计数与观测网关）  
   *一句话：免费每月发送并记录10,000次请求，作为LLM应用的控制面板。*  
   **上手命令/链接**：访问 [https://portkey.ai/](https://portkey.ai/) 并使用提供的 API key 对接任意模型。

3. **evalship**（简单的提示词监控与评估）  
   *一句话：私有仓库免费容纳2用户，每月250k事件，30天历史记录，助你每日排查AI特性问题。*  
   **上手命令/链接**：访问 [https://evalship.com/](https://evalship.com/) 注册，创建私有仓库即可开始监控你的 prompts 与 responses。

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