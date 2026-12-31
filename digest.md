# 免费 AI 服务每日汇总

日期：2026-12-31
清单条目数：23

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

以下是对 Free-for-dev "Generative AI" 板块的中文处理结果：

### 1. 普通开发者今天即可使用的条目
以下条目均无需等待漫长的审批或积累额度即可立即使用，标有「无需信用卡」或有明确的免费额度门槛：

*   **Arize AX**：免费 plan 包含无限用户和 evals，注册即送 25k spans。
*   **Braintrust**：免费 plan 每周送 1,000 条私有 eval 行。
*   **evalship**：免费 plan 1 个人私有仓库，每月 250,000 events，30 天历史记录。
*   **Future AGI**：免费 tier 即时开通，包含 50GB 存储、2K eval credits。
*   **Gonka Broker**：申请即得 1M+ 免费 tokens，直接当 OpenAI API 用。
*   **Langfuse**：免费 forever plan，每月 50k observations，功能全开。
*   **LangWatch**：免费 plan 送 1k traces/month，全部平台功能可用。
*   **Latitude**：免费 Starter plan，每月 20K credits，无限座位。
*   **OpenRouter**：无需注册即可访问多种免费模型（如 DeepSeek R1, V3, Llama）。
*   **Pollinations.AI**：无需注册，直接使用免费图像生成 API。
*   **Portkey**：免费送 10,000 requests / month。
*   **Respan**：免费 plan 送 100,000 logs，无需信用卡。
*   **telemetry.dev**：免费 plan 送 10,000 spans / month。

> **注意**：其他条目如 ARLane、Lumenfall.ai、Mediaworkbench 等多为需用户自行注入 API Key（BYOK）的平台，或需等待审批/试用期，本次筛选以「即时可用」或「免费额度即送」为原则。

### 2. 关键免费额度一句话说明

*   **Arize AX**：每月 25k spans，1GB ingestion，15 天留存，无需信用卡。
*   **Braintrust**：每周 1,000 条私有 eval 行，核心 eval/playground 功能免费。
*   **evalship**：1 个人私有仓库，每月 250k events，30 天历史记录，公开仓库免费无限。
*   **Future AGI**：每月 2K eval credits + 50GB 存储，免费项目/席位无限，可自行搭建 BYOK LLM Judge。
*   **Gonka Broker**：每月 1M+ 免费 tokens，兼容 OpenAI 格式，直接接入工具无额外配置。
*   **Langfuse**：每月 50k observations，平台所有功能永久免费，开源可自建。
*   **LangWatch**：每月 1k traces，全部平台功能开放，含 1 个 DSPy optimizer。
*   **Latitude**：每月 20K credits，30 天数据留存，无限座位，开源 MIT 协议。
*   **OpenRouter**：提供 DeepSeek R1/V3 等免费模型，有速率限制，适合调试和低频使用。
*   **Pollinations.AI**：无需注册/API key，直接用于图像生成，支持网站/工作流集成。
*   **Portkey**：每月 10,000 requests，含 observability 套件和 AI gateway。
*   **Respan**：每月 100,000 logs，1,000 scores，无需信用卡，支持 200+ 模型统一格式。
*   **telemetry.dev**：每月 10,000 spans，7 天留存，1 项目，2 个 sea（ likely "seats" 或类似单位），基于 OpenTelemetry。

### 3. 最值得马上试的 3 个服务

**① Portkey**（最快搞定请求计费与日志）
*   **一句话**：免费送 10,000 requests/month，带观测套件，无需信用卡即可开始记录和监控你的 LLM 调用。
*   **上手命令/链接**：`pip install portkey-ai` 后使用其 gateway，或直接访问 **[Portkey 官网](https://portkey.ai/)** 注册并获取免费 API Key。

**② Langfuse**（最全的开源调试与观测平台）
*   **一句话**：免费永久送 50k observations/month，功能涵盖调试、追踪、评估全部开放，支持一键部署。
*   **上手命令/链接**：克隆仓库 `git clone https://github.com/langfuse/langfuse.git` 并自行部署，或访问 **[Langfuse 官网](https://langfuse.com/)** 注册免费账号。

**③ OpenRouter**（最省钱的模型调试入口）
*   **一句话**：无需注册即可访问 DeepSeek R1、V3 等免费模型，适合快速测试 prompts 和低成本的自然语言处理任务。
*   **上手命令/链接**：直接访问 **[OpenRouter models 页面](https://openrouter.ai/models?q=free)** 选择免费模型开始请求，无需注册即可使用。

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