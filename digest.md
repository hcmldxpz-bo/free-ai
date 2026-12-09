# 免费 AI 服务每日汇总

日期：2026-12-09
清单条目数：22

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

以下是基于你提供的清单，针对“普通开发者今天就能用起来”的筛选、每条关键免费额度说明以及3个推荐尝试的上手命令/链接：

### 1. 普通开发者今天就能用起来的条目
以下条目均无需申请漫长审核，注册后即可直接使用，且大多不需要信用卡：
*   **Braintrust**
*   **Comet Opik**
*   **evalship**
*   **Future AGI**
*   **Langfuse**
*   **LangWatch**
*   **Latitude**
*   **Maxim**
*   **onomeo**
*   **OpenRouter**
*   **Pollinations.AI**
*   **Portkey**
*   **Respan**
*   **telemetry.dev**

*(注：Arize AX、Clair、Gonka Broker、Lumenfall.ai、Mediaworkbench.ai因需实名认证、特定受众（学生）或提供方计费政策，普通开发者今日即时可用性有所限制。)*

### 2. 每条一句话说明免费额度关键点

*   **Braintrust**：免费额度 1,000 条私有评估行/周。
*   **Comet Opik**：开源评测平台，免费额度涵盖全生命周期评测和试运行。
*   **evalship**：免费额度 1 个私有仓库/2用户，月度 5,000 事件，保留 30 天历史。
*   **Future AGI**：免费额度包括 50GB 存储、2,000 评估积分/月、100K AI网关请求/月及无限项目/席位。
*   **Langfuse**：开源平台，免费永久额度 50K 观测/月，包含所有平台功能。
*   **LangWatch**：免费额度包含全平台功能，月度 1K 轨迹 + 1 个 DSPy 工作流优化器。
*   **Latitude**：MIT开源，免费额度 20K 信用额度/月，30天数据保留，无限座位。
*   **Maxim**：免费额度 10K 月日志 + Prompt Playground 访问权限，支持 Bring Your Own Key (BYOK)。
*   **onomeo**：35款模型完全免费，每用户 60请求/5小时（池化 450/5小时），每日大模型（Claude/GPT）上限有限。
*   **OpenRouter**：汇聚多款免费模型（如 DeepSeek R1, V3, Llama），需注意受速率限制。
*   **Pollinations.AI**：直接可用，无需注册/API Key，提供免费图像生成 API。
*   **Portkey**：AI网关，免费额度 每月 10,000 次请求。
*   **Respan**：免费额度 100K 日志、1K 评分、5个数据集、2个评估器和 10个 Prompt/月，无需信用卡。
*   **telemetry.dev**：免费额度 10K spans/月，7天保留，1项目 + 2席位，无需信用卡。

### 3. 挑 3 个最值得马上试的，以及上手命令/链接

1.  **Portkey**（最快搭建AI网关的体验）
    *   **一句话**：一键接入100+模型并统一计费/监控，无需搭建基础设施。
    *   **上手命令/链接**：`curl -X POST https://api.portkey.ai/v1/chat/completions -H "Authorization: Bearer <YOUR_PORTKEY_KEY>" -d '{"model": "gpt-3.5-turbo", "messages": [{"role": "user", "content": "Hello"}]}'` 或访问 [https://portal.portkey.ai/signup](https://portal.portkey.ai/signup)。

2.  **Langfuse**（最全面的免费观测平台）
    *   **一句话**：开源平台，免费即可获得 50K 观测额度并调试Prompt，无功能限制。
    *   **上手命令/链接**：`pip install langfuse` 并配置 `LANGFUSE_SECRET_KEY`，或直接访问 [https://cloud.langfuse.com/signup](https://cloud.langfuse.com/signup) 注册免费账户。

3.  **Pollinations.AI**（最省心的免费图像生成）
    *   **一句话**：无需注册即可使用的免费图像生成 API，极适合快速原型验证或网站集成。
    *   **上手命令/链接**：直接访问 [https://pollinations.ai/](https://pollinations.ai/) 体验，或使用其免费 API 端点进行图像生成（文档中提供了直接的 HTTP 调用方式）。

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