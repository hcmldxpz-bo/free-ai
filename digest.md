# 免费 AI 服务每日汇总

日期：2026-12-21
清单条目数：23

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

以下是对 free-for-dev "Generative AI" 板块的筛选与整理，按您的要求使用简体中文回答。

### 1) 普通开发者今天就能用起来的条目
以下 12 个条目可以在无需信用卡或复杂审核的情况下，立即开始使用或快速上手：

*   **Arize AX**
*   **Braintrust**
*   **Comet Opik**
*   **evalship**
*   **Future AGI**
*   **Langfuse**
*   **Latitude**
*   **Lumenfall.ai**
*   **Maxim**
*   **onomeo**
*   **OpenRouter**
*   **Pollinations.AI**
*   **Portkey**
*   **ReportGPT**
*   **Respan**
*   **telemetry.dev**

### 2) 每条一句话说明免费额度的关键点

*   **Arize AX**：免费无限用户和评估，每月 25k spans、1GB ingestion，15 天留存，无需信用卡。
*   **Braintrust**：免费计划每周最多 1,000 条私有评估行。
*   **Comet Opik**：开源评估与测试平台，免费额度覆盖评测、测试和生产流程。
*   **evalship**：免费私有仓库供 2 位用户使用，每月 250,000 事件，30 天历史记录；公开仓库免费无限制。
*   **Future AGI**：免费套餐每月 50GB 存储、2,000 评估积分、100k AI网关请求，并支持无限项目/成员。
*   **Langfuse**：开源平台，免费永久方案每月 50k observations（观察），包含所有平台功能。
*   **Latitude**：开源平台，免费 starter 方案每月 20k credits（积分），30 天数据保留，无限座位。
*   **Lumenfall.ai**：平台免费使用零 markup，注册用户可无限使用 FLUX.1 [schnell] FP8 模型；其他模型按提供方价格计费。
*   **Maxim**：免费每月 10k logs（日志），包含 prompt playground（提示词游乐场）和 simulations（模拟）功能，需自带 API Key (BYOK)。
*   **onomeo**：提供一套密钥调用 dozens（几十）AI 模型，35 个模型完全免费（每用户 60 requests / 5 小时，池化 450 / 5 小时），每日检查积分可用 Claude/GPT 等大模型，有日限制。
*   **OpenRouter**：汇聚多种免费模型（如 DeepSeek R1, V3, Llama），免费使用但受速率限制；同时提供付费模型供高级需求。
*   **Pollinations.AI**：免费图像生成 AI，无需注册或 API Key，提供多种网站/工作流集成选项。

### 3) 挑 3 个最值得马上试的，并写上手命令或链接

*   **Pollinations.AI (最快，零门槛)**
    *   **一句话**：无需注册即可直接使用的免费图像生成 API。
    *   **上手命令/链接**：直接访问网页 [https://pollinations.ai/](https://pollinations.ai/) 或使用其简单的 HTTP API，无需 API Key 即可生成图片。

*   **OpenRouter (最全，模型选择多)**
    *   **一句话**：汇集了多种免费大模型（包括 DeepSeek, Llama 等）的统一接口。
    *   **上手命令/链接**：访问 [https://openrouter.ai/models?q=free](https://openrouter.ai/models?q=free) 选择免费模型，或使用 OpenAI 兼容的格式调用：`curl -H "Authorization: Bearer YOUR_TOKEN" -H "Content-Type: application/json" -d '{"model":"openrouter/free-model-name","messages":[{"role":"user","content":"Hello"}]}' https://openrouter.ai/api/v1/chat/completions`

*   **Langfuse (最适合代码集成与调试)**
    *   **一句话**：开源 LLM 工程平台，免费额度足够日常调试和观测，无信用卡门槛。
    *   **上手命令/链接**：访问 [https://langfuse.com/](https://langfuse.com/) 注册账户，或直接使用其 Python/SDK 集成：`pip install langfuse` 并按照文档配置密钥开始追踪您的 LLM 调用。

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