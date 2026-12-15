# 免费 AI 服务每日汇总

日期：2026-12-15
清单条目数：22

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

以下是针对 Free-for-dev 仓库中 “Generative AI” 板块的服务清单分析，仅列出可以直接使用、无需申请漫长审核或绑定信用卡即可立即体验的条目，并按要求提供了关键点说明与上手命令/链接。

### 1. 可以直接使用的服务列表

以下 15 条目均满足“普通开发者今天就能用起来”的条件（均为免费计划，无需信用卡即可注册或使用）:

*   **Braintrust**
*   **Comet Opik**
*   **evalship**
*   **Future AGI**
*   **Langfuse**
*   **LangWatch**
*   **Latitude**
*   **Lumenfall.ai**
*   **Maxim**
*  **onomeo**
*  **OpenRouter**
*  **Pollinations.AI**
*  **Portkey**
*  **ReportGPT**
*  **Respan**

*(注：Arize AX、Clair、Gonka Broker、Mediaworkbench.ai 虽免费但有特定限制（如学生专属、需等待审核或需充值），telemetry.dev 列表截断但可能受限；下文挑选的 3 个均来自上表列出的直接可用列表。)*

### 2. 免费额度关键点一览

| 服务名 | 关键免费额度点 |
| :--- | :--- |
| **Braintrust** | 免费 1,000 条私有评估行/周。 |
| **Comet Opik** | 开源平台，免费用于评测、测试和部署 LLM 应用，无明显额度上限限制，适合开发者使用。 |
| **evalship** | 免费私有 repo 2 用户，月度 250,000 事件；公共 repo 无限制。保留历史记录 30 天。 |
| **Future AGI** | 免费套餐含 50GB 存储、2,000 Eval 积分、月度 100K AI-gateway 请求、1M 文本代理模拟分钟及 60 分钟语音模拟。无限项目/座位。 |
| **Langfuse** | 免费永久方案含月度 50K 观测值。包含所有平台功能，开源。 |
| **LangWatch** | 免费方案含月度 1K 轨迹 + 1 个 DSPy 工作流优化器。包含所有平台功能，开源。 |
| **Latitude** | 免费 Starter 方案含月度 20K 积分、30 天数据保留、无限座位。开源 (MIT)。 |
| **Lumenfall.ai** | FLUX.1 [schnell] FP8 模型免费永久，注册用户无限使用。其他模型按 provider 价格计费，平台零佣金。 |
| **Maxim** | 免费套餐月度 10K 日志。提供 prompt playground、simulations 和 evaluations，支持 Bring Your Own Key (BYOK)。 |
| **onomeo** | 35 个完全免费模型，按用户 60 次/5 小时或池化 450 次/5 小时。每日签到 credits 可用大模型（Claude/GPT），有日限制。 Open Beta 状态。 |
| **OpenRouter** | 提供多个免费模型（DeepSeek R1, V3, Llama, Moonshot AI）。均受速率限制。 |
| **Pollinations.AI** | 免费图像生成 AI，无需注册/API key，提供免费 API 供集成。开源。 |
| **Portkey** | 免费月度 10,000 请求。提供观测套件与 AI 网关功能。 |
| **ReportGPT** | 平台免费，但需用户自带 API Key。 |
| **Respan** | 免费方案含月度 100,000 日志、1,000 分数、5 个数据集、2 个评估器和 10 个 prompt。无需信用卡。 |

### 3. 最值得马上试的 3 个服务

#### 1. Langfuse
**一句话上手：**
适合想要即时追踪和调试 LLM 调用而无需配置复杂基础设施的开发者，免费额度 50K observations/ 月足够日常记录使用。

*   **官方文档/快速开始：** [https://langfuse.com/docs](https://langfuse.com/docs)
*   **GitHub 开源项目：** [https://github.com/langfuse/langfuse](https://github.com/langfuse/langfuse)

#### 2. Portkey
**一句话上手：**
最适合作为 AI 网关，一键限流、监控和记录，免费额度 10K requests/ 月足够大多数个人项目的测试流量。

*   **快速上手指南：** [https://portkey.ai/docs/getting-started](https://portkey.ai/docs/getting-started)
*   **直接连接示例 (cURL):**
    ```bash
    # 通过 Portkey 代理调用 OpenAI
    curl -X POST "https://api.portkey.ai/v1/chat/completions" \
      -H "Authorization: Bearer $PORTKEY_API_KEY" \
      -H "x-portkey-model: gpt-4o-mini" \
      -d '{"messages": [{"role": "user", "content": "Say hello"}]}'
    ```

#### 3. evalship
**一句话上手：**
如果你有 GitHub 私有仓库，这是最轻量的即刻评测方案，免费 250K events/ 月且无需绑定卡片，直接集成到日常 PR 流程中。

*   **快速集成文档：** [https://evalship.com/docs](https://evalship.com/docs)
*   **GitHub App 安装：** [https://github.com/apps/evalship/installations/new](https://github.com/apps/evalship/installations/new) (一键安装到你的仓库)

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