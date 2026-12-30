# 免费 AI 服务每日汇总

日期：2026-12-30
清单条目数：23

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

以下是筛选出的免费服务清单，仅列出普通开发者今天即可直接使用的条目，并提供关键限额说明与上手命令/链接：

### 1. 可直接使用的服务清单

- **Braintrust** (https://www.braintrustdata.com/)
- **evalship** (https://evalship.com)
- **Future AGI** (https://futureagi.com)
- **Gonka Broker** (https://gonkabroker.com/)
- **Langfuse** (https://langfuse.com/)
- **LangWatch** (https://langwatch.ai)
- **Latitude** (https://latitude.so)
- **OpenRouter** (https://openrouter.ai/models?q=free)
- **Pollinations.AI** (https://pollinations.ai/)
- **Portkey** (https://portkey.ai/)
- **Respan** (https://www.respan.ai/)

*(注：其他条目或涉及特定群体（如学生、Azure/OpenAI专属）或需要等待开放的服务已在筛选中排除。)*

### 2. 关键免费额度一句话概述

- **Braintrust**：每周最多 1,000 条私有评估行。
- **evalship**：免费私有仓库 2 用户，月度 250,000 事件，保留 30 天。
- **Future AGI**：送 50GB 存储、2,000 评估积分，月度 100,000 次 AI 网关请求和 100 万文本代理模拟 token。
- **Gonka Broker**：每月 100 万免费 Token，兼容 OpenAI 格式的 API。
- **Langfuse**：永久免费，月度 50,000 次观测记录，功能全开放。
- **LangWatch**：月度 1,000 轨迹，含 1 个 DSPy 工作流优化器。
- **Latitude**：月度 20,000 积分，30 天数据保留，无限用户。
- **OpenRouter**：提供多种免费模型（如 DeepSeek R1、Llama），有速率限制。
- **Pollinations.AI**：无需注册即可使用的免费图像生成 API。
- **Portkey**：每月最多发送 10,000 请求。
- **Respan**：每月 100,000 日志，1,000 得分，无需信用卡。

### 3. 最值得马上试的 3 个服务及上手命令/链接

1. **Langfuse**（LLM 调试与观测）
   - 上手命令：`pip install langfuse` 并按照界面提示将 `LANGFUSE_PUBLIC_KEY` 与 `LANGFUSE_SECRET_KEY` 填入环境变量，即可在代码中自动追踪 LLM 调用。
   - 链接：https://langfuse.com/

2. **OpenRouter**（聚合多种免费模型）
   - 上手命令：使用 `openrouter` 作为代理，示例 `export OPENAI_API_KEY=sk-or-xxx`（替换为 OpenRouter 的密钥），然后使用 `openrouter.completion("deepseek/r1:free", "Hello")` 调用免费模型。
   - 链接：https://openrouter.ai/models?q=free

3. **Respan**（多模型统一格式与高额日志额度）
   - 上手命令：获取 API Key 后直接使用标准 OpenAI 格式调用，示例 `curl -X POST https://api.respan.ai/v1/chat/completions -H "Content-Type: application/json" -d '{"model":"gpt-3.5-turbo","messages":[{"role":"user","content":"Tell me a joke"}]}'`。
   - 链接：https://www.respan.ai/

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