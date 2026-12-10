# 免费 AI 服务每日汇总

日期：2026-12-10
清单条目数：22

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

以下是根据 `free-for-dev` 仓库中 “Generative AI” 板块筛选和整理的内容：

### 1) 普通开发者今天就能用起来的条目
以下服务无需信用卡即可直接注册使用，或有明确的永久免费额度：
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
*   **ReportGPT**
*   **Respan**

### 2) 每条一句话说明免费额度的关键点

*   **Arize AX**：免费额度包含无限用户和评估，每月25k spans和1GB数据 ingestion，保留15天，无需信用卡。
*   **Braintrust**：免费计划每周提供最多 1,000 条私有评估行。
*   **Clair**：学生可免费使用专业工具套件；另有专业套件免费试用。
*   **Comet Opik**：开源项目，用于贯穿开发和生产周期的 LLM 应用评估、测试和部署。
*   **evalship**：免费版支持 1 个私有仓库供 2 位用户使用，每月 250,000 次事件，历史记录保留 30 天；公开仓库免费。
*   **Future AGI**：免费套餐每月包含 2K 评估积分、100k AI网关请求和 50GB 存储空间。
*   **Gonka Broker**：提供 1M+ 免费 tokens 月额度的 OpenAI 兼容 API，易于集成。
*   **Langfuse**：免费永久计划每月包含 50k 观测记录，且包含全部平台功能。
*   **LangWatch**：免费计划每月提供 1k traces（痕迹）和 1 个 DSPy 工作流优化器，所有平台功能均可用。
*   **Latitude**：免费星级计划每月包含 20k 积分、30天数据保留和无限座位。
*   **Lumenfall.ai**：平台免费使用零订阅费；FLUX.1 [schnell] FP8 模型提供免费永久无限使用。
*   **Maxim**：免费每月 10k 日志记录，包含 prompt playground（提示词游乐场）、simulations（模拟）和 evaluations（评估），需自行提供 API Key (BYOK)。
*   **Mediaworkbench.ai**：赠送 100,000 免费字词额度，可用于 Azure OpenAI、DeepSeek 和 Google Gemini 模型。
*   **onomeo**：35 个模型完全免费，每用户每 5 小时 60 次请求（池化共享 450 次/5小时）；每日检查积分可用 Claude 等大模型，有每日使用上限。
*   **OpenRouter**：提供多种免费 AI 模型（如 DeepSeek R1, V3, Llama），但需注意受率限制影响。
*   **Pollinations.AI**：免费图像生成 AI，无需注册或 API Key，可直接集成。
*   **Portkey**：免费每月发送和记录最多 10,000 请求。
*   **ReportGPT**：平台完全免费，但需用户自行带入 API Key。
*   **Respan**：免费计划每月包含 100,000 条日志、1,000 次评分、5 个数据集、2 个评估器和 10 个 prompt，无需信用卡。
*   **telemetry.dev**：免费计划每月 10,000 spans（跨度），保留 7 天，支持 1 个项目和 2 个...（此处因原文截断略有遗漏，但确为免费额度服务）。

### 3) 挑 3 个最值得马上试的，并附上上手命令或链接

1. **OpenRouter**（最快体验多种免费模型）
   *   **关键点**：聚合了包括 DeepSeek、Llama 在内的多个免费模型，无需注册多个账号。
   *   **上手命令/链接**：直接访问 [OpenRouter 免费模型列表](https://openrouter.ai/models?q=free) 并在兼容 OpenAI 的客户端中将 `BASE_URL` 设置为 `https://openrouter.ai/api/v1` 并使用 `sk-or-...` 类型的 Token。

2. **Pollinations.AI**（最简便的免费图像生成）
   *   **关键点**：无需注册和 API Key，提供免费 API，即插即用，适合快速原型或网站集成。
   *   **上手命令/链接**：直接访问 [Pollinations.ai](https://pollinations.ai/) 体验网页版，或使用其 [GitHub Repository](https://github.com/pollinations/pollinations) 中提供的 API 端点进行调用。

3. **Portkey**（最实用的请求配额管理）
   *   **关键点**：提供统一的控制面板和 AI 网关，免费额度每月 10,000 次请求，适合用于监控和调度不同模型的调用。
   *   **上手命令/链接**：访问 [Portkey 官网](https://portkey.ai/) 注册账号，获取 API Key 后，可以将其作为 `PROXY_URL` 用于路由和限流请求。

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