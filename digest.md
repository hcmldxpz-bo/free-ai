# 免费 AI 服务每日汇总

日期：2026-11-30
清单条目数：22

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

以下是根据 Free-for-dev 仓库“Generative AI”板块筛选的免费服务清单，重点筛选了普通开发者今天即可使用的服务，并给出了关键点说明及上手建议。

### 1. 普通开发者今天就能用起来的条目
以下服务均可立即注册使用，无需等待漫长的审核或特定资格：
*   **Langfuse**
*   **OpenRouter**
*   **Portkey**
*   **Pollinations.AI**
*   **telemetry.dev**
*   **Respan**
*   **Future AGI**
*   **Gonka Broker**
*   **Braintrust**
*   **evalship**

### 2. 免费额度关键点一览

| 服务名 | 关键免费额度点 |
| :--- | :--- |
| **Langfuse** | 50K observability events/月，永久免费，无卡限制。 |
| **OpenRouter** | 可使用 DeepSeek R1、Llama 等免费模型，有速率限制。 |
| **Portkey** | 10,000 requests/月，无卡限制。 |
| **Pollinations.AI** | 免费图像生成 API，无签名/密钥要求。 |
| **telemetry.dev** | 10,000 spans/月，7天留存，无卡限制。 |
| **Respan** | 100,000 logs/月，5 datasets，无卡限制。 |
| **Future AGI** | 2K eval credits/月，50GB存储，100K AI-gateway requests，无卡限制。 |
| **Gonka Broker** | 1M+ 免费 tokens/月，OpenAI 兼容接口。 |
| **Braintrust** | 1,000 private eval rows/周。 |
| **evalship** | 1 私有仓库/2用户，5,000 events/月，公有仓库无限制。 |

### 3. 最值得马上试的 3 个服务

#### ① Langfuse（最佳全局观测平台）
**一句话说明**：免费永久额度 50K events/月，无需信用卡，功能齐全，适合追踪和调试任何 LLM 应用。
**上手命令/链接**：
```bash
# 快速启动 Langfuse 服务 (Docker)
docker run -p 3000:3000 -p 5432:5432 ghcr.io/langfuse/langfuse:latest
```
访问 http://localhost:3000 开始记录你的第一个 LLM 链路。

#### ② OpenRouter（最佳免费模型入口）
**一句话说明**：免费提供 DeepSeek R1、Llama 等开源模型的统一 API，无需注册多个账号，直接通过现有的 OpenAI 格式调用。
**上手命令/链接**：
```bash
# 使用 curl 调用免费的 DeepSeek R1 模型
curl -X POST https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer sk-or-" \
  -H "Content-Type: application/json" \
  -d '{"model":"deepseek/r1:free","messages":[{"role":"user","content":"说一个关于编程的笑话"}]}'
```
网址：https://openrouter.ai/models?q=free

#### ③ Portkey（最佳请求控制与日志）
**一句话说明**：免费配额 10,000 requests/月，提供 AI Gateway 功能，可以统一管理不同厂商的 API Key，并记录请求日志便于后续分析。
**上手命令/链接**：
```bash
# 示例：通过 Portkey 统一调用 OpenAI (免费额度计入月度配额)
export PORTKEY_API_KEY="sk-..." # 注册后获得的密钥
# 使用 Portkey SDK 或直接通过其 Gateway URL 转发请求
```
网址：https://portkey.ai/ (注册后可在 Dashboard 查看 Quickstart)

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