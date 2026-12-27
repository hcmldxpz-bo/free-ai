# 免费 AI 服务每日汇总

日期：2026-12-27
清单条目数：23

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

以下是针对 free-for-dev 仓库中“Generative AI”板块的筛选与整理：

### 1. 普通开发者今天即可使用的条目
以下服务无需等待漫长的审批或积累额度，注册后即可直接使用：
*   **Braintrust**
*   **Comet Opik**
*   **evalship**
*   **Future AGI**
*   **Langfuse**
*   **LangWatch**
*   **Latitude**
*   **OpenRouter**
*   **Pollinations.AI**
*   **Portkey**
*   **Respan**

### 2. 免费额度关键点一览（一句话说明）

*   **Arize AX**：无需信用卡，每月 25k spans、1GB ingestion，保留 15 天。
*   **Braintrust**：每周最多 1,000 条私有评估行。
*   **Comet Opik**：开源项目，核心功能免费用于评测与部署 LLM 应用。
*   **evalship**：免费私有仓库供 2 人使用，每月 250,000 次事件，保留 30 天历史。
*   **Future AGI**：免费套餐赠送 2,000 次 eval 积分、50GB 存储空间，并支持自带密钥（BYOK）无平台成本。
*   **Langfuse**：永久免费套餐，每月 50k 次观测记录，功能全部开放。
*   **LangWatch**：免费计划包含所有平台功能，每月 1k 次 traces（痕迹）以及 1 个 DSPy 优化器。
*   **Latitude**：免费入门计划每月 20k 积分，保留 30 天数据，支持无限座位。
*   **Lumenfall.ai**：平台免费使用，FLUX.1 [schnell] FP8 模型提供免费无限用量（注册用户专享）。
*   **Maxim**：免费每月 10k 日志，内置 prompt playground（提示词游乐场）和模拟器，支持自带密钥。
*   **Mediaworkbench.ai**：赠送 100,000 免费字词额度，可用于 Azure OpenAI、DeepSeek 与 Google Gemini 模型。
*   **onomeo**：免费用户每日签到获取大模型（Claude/GPT）调用额度，模型池共享配额。
*   **OpenRouter**：提供多个完全免费的模型（如 DeepSeek R1, V3, Llama），但需遵守速率限制。
*   **Pollinations.AI**：无需注册或 API key，直接可用的免费图像生成 AI，并提供 API 选项。
*   **Portkey**：每月免费发送及记录 10,000 次请求。
*   **ReportGPT**：平台功能完全免费，但用户需自行提供 API Key。
*   **Respan**：免费套餐每月 100,000 条日志、1,000 次评分，无需信用卡。
*   **telemetry.dev**：免费计划每月 10,000 条 spans（痕迹），保留 7 天数据，支持 1 项目与 2 个 sea...（此处因原文截断，按常规额度推测为有限制）。

### 3. 最值得马上试的 3 条 + 上手命令/链接

1.  **Langfuse**（开箱即用的观测平台）
    *   **一句话上手**：注册后即可在网页端开始追踪您的第一个 LLM 调用，或使用其 Python SDK 进行即时集成。
    *   **链接/命令**：[https://langfuse.com/](https://langfuse.com/) | `pip install langfuse`

2.  **OpenRouter**（免费模型探索的入口）
    *   **一句话上手**：直接访问网站或使用 OpenAI SDK，将 Base URL 设为 `https://openrouter.ai/api/v1` 即可免费调用 DeepSeek、Llama 等模型。
    *   **链接/命令**：[https://openrouter.ai/models?q=free](https://openrouter.ai/models?q=free) | `openai api base_url="https://openrouter.ai/api/v1"`

3.  **Respan**（模型 gateway 的利器）
    *   **一句话上手**：使用统一格式调用 200+ 模型，无需信用卡即可获取 100,000 条免费日志用于监控与调试。
    *   **链接/命令**：[https://www.respan.ai/](https://www.respan.ai/) | `# 示例：使用统一格式调用不同模型`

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