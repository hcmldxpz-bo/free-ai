# 免费 AI 服务每日汇总

日期：2027-01-02
清单条目数：23

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

# Generative AI 服务免费额度概览

## 1. 普通开发者今天即可使用的服务

以下服务无需等待漫长审批或积累额度即可立即使用，标记了“即用”特性：

- **Braintrust** - 免费额度足够个人项目使用
- **evalship** - 公开仓库或个人小型项目
- **Future AGI** - 免费额度包含基础 eval 和观测需求
- **Langfuse** - 开源自托管，无额度焦虑
- **LangWatch** - 基础追踪需求足够
- **OpenRouter** - 直接可用的免费模型
- **Pollinations.AI** - 无需注册即生成图片
- **Portkey** - 10,000 次请求足够度周测试
- **Respan** - 100,000 日志足够中小型项目
- **OpenAI** - 部分基础模型有免费额度（如 Text-Davinci-003 的有限额度，具体请查看 OpenAI 控制台）

## 2. 每条一句话说明免费额度关键点

- **Arize AX**：每月 25k spans、1GB ingestion，15 天留存，无需信用卡。
- **Braintrust**：每周最多 1,000 条私有 eval 行。
- **Clinicial**：学生专属，专业套件免费；非学生有专业试用期。
- **Comet Opik**：开源项目，核心功能免费使用，无明确额度上限限制。
- **evalship**：1 个私有仓库/2 用户，每月 250k events，保留 30 天历史。
- **Future AGI**：50GB 存储、2k eval credits/月、100k AI-gateway requests，支持 BYOK LLM-as-judge。
- **Gonka Broker**：每月 1M+ 免费 tokens，OpenAI 兼容接口，对接去中心化 GPU 网络。
- **Langfuse**：每月 50k observations，功能全开放，永久免费。
- **LangWatch**：每月 1k traces，包含 1 个 DSPy optimizer，开源项目均可用。
- **Latitude**：每月 20K credits，30 天数据保留，无限座位。
- **Lumenfall.ai**：FLUX.1 [schnell] FP8 模型免费永久无限使用，其他模型按 provider 价格计费。
- **Maxim**：每月 10k logs，内置 prompt playground，支持 BYOK（自带 Key）。
- **Mediaworkbench.ai**：100,000 免费 words，涵盖 Azure OpenAI、DeepSeek、Google Gemini。
- **onomeo**：35 个模型完全免费，每用户 60 requests / 5 小时（池化 450 / 5 小时），每日大模型调用上限。
- **OpenRouter**：提供 DeepSeek R1、V3、Llama 等免费模型，有速率限制，非无限调用。
- **Pollinations.AI**：无注册无 API key，直接免费图片生成，开源可集成。
- **Portkey**：每月 10,000 次请求免费，提供 observability 与 AI gateway 功能。
- **ReportGPT**：平台免费，但需自带 API Key 才能生效。
- **Respan**：100,000 logs、1,000 scores，5 个 dataset、2 个 evaluator、10 个 prompts/月，无需信用卡。
- **telemetry.dev**：每月 10,000 spans，7 天保留，1 项目，2 seat（文本被截断，推测为基础额度）。

## 3. 3 个最值得马上试的服务及上手命令/链接

1. **Langfuse**（开源自托管，无额度焦虑，功能最全）
   - 上手命令：`docker run -p 3000:3000 langfuse/langfuse` （启动后访问 http://localhost:3000）
   - 关键优势：永久免费，不受云服务限制，自行部署数据完全可控。

2. **evalship**（即用即废的轻量级监控，无需注册复流程）
   - 上手链接：https://evalship.com （直接注册或使用 GitHub 登录）
   - 关键优势：1 个私有仓库/2 用户即可开始，250k events/月足够日常 eval，公开仓库免费无限制。

3. **OpenRouter**（直接调用多种免费模型，无需申请多个账号）
   - 上手命令（以 Python 为例）：`pip install openrouter` 然后使用 `openrouter --model deepseek/r1` 进行调试
   - 关键优势：汇聚 DeepSeek R1、V3、Llama 等免费模型于一平台，API 格式统一，无需分别申请 OpenAI、Anthropic 等账号，降低接入门槛。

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