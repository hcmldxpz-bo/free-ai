# 免费 AI 服务每日汇总

日期：2027-01-01
清单条目数：23

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

# Free-for-dev: Generative AI 服务快速上手指南

### 1) 普通开发者今天就能用起来的条目
以下服务无需信用卡即可直接注册使用，或有明确的永久免费额度：
*   **OpenRouter**：聚合多种免费模型（如 DeepSeek R1, V3, Llama）的入口。
*   **Pollinations.AI**：免费图片生成，无需注册 API Key。
*   **Respan**：LLM 观测与网关，免费额度丰富（10万 logs/月）。
*   **Langfuse**：开源 LLM 工程平台，永久免费计划包含全部功能。
*   **LangWatch**：LLMOps 平台，免费计划包含所有功能。
*   **Latitude**：开源 LLM 观测平台，免费计划包含基本功能。
*   **evalship**：AI 提示词监控与评估，免费额度足够日常使用。
*   **Portkey**：Gen AI 应用控制面板，免费月额 1万请求。
*   **Maxim**：LLM 评估与观测平台，免费包含 Prompt Playground。
*   **Braintrust**：提供 1,000 条私有评估行/周的免费额度。

### 2) 每条一句话说明免费额度的关键点

*   **OpenRouter**：提供 DeepSeek R1、V3 等多种免费模型，但需注意受速率限制。
*   **Pollinations.AI**：完全免费的图片生成 API，无需注册即可使用，支持网站集成。
*   **Respan**：免费计划每月包含 100,000 logs、1,000 scores，且无需信用卡。
*   **Langfuse**：永久免费计划每月包含 50k observations，且开源且功能全。
*   **LangWatch**：免费计划包含所有平台功能，但每月仅有 1k traces 限制。
*   **Latitude**：免费 Starter 计划每月 20K credits，30-day 数据保留，支持无限座位。
*   **evalship**：免费额度包括 1 private repo 供 2 用户使用，每月 250,000 events，保留 30 天历史。
*   **Portkey**：免费每月送 10,000 请求，作为 Gen AI 应用的控制面板。
*   **Maxim**：免费 tier 每月 10k logs，并提供 Prompt Playground、simulations 和 evaluations 功能。
*   **Braintrust**：免费计划每周赠送 1,000 条 private eval rows。

### 3) 挑 3 个最值得马上试的，并附上上手命令/链接

1.  **OpenRouter**（最快访问多种免费模型的方式）
    *   **一句话/链接**：直接访问 https://openrouter.ai/models?q=free 开始调用 DeepSeek R1 等模型，无需搭建环境。
    *   **命令行示例 (cURL)**:
        ```bash
        curl -X POST https://openrouter.ai/api/v1/chat/completions \
        -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
        -H "Content-Type: application/json" \
        -d '{"model": "deepseek/r1:free", "messages": [{"role": "user", "content": "Hello"}]}'
        ```

2.  **Respan**（免费额度高、模型兼容性强的观测平台）
    *   **一句话/链接**：注册后即可使用，免费额度包括 100,000 logs/月，支持 200+ 模型统一格式。
    *   **快速上手**：访问 https://www.respan.ai/ 并使用提供的 API Key 接入你的应用，无需信用卡。

3.  **Langfuse**（开源且功能最完善的永久免费观测平台）
    *   **一句话/链接**：https://langfuse.com/ 的 Free Forever 计划即可使用，包含调试、分析和迭代的全部功能。
    *   **Docker 快速部署**:
        ```bash
        docker run -p 3000:3000 -p 9464:9464 langfuse/langfuse:latest
        # 部署完成后访问 http://localhost:3000 并使用演示模式或注册账户
        ```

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