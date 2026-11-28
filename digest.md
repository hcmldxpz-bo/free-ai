# 免费 AI 服务每日汇总

日期：2026-11-28
清单条目数：22

## AI 摘要

> 摘要引擎：OpenRouter 免费模型

# 免费开发者即刻可用的 Generative AI 服务清单

根据 Free-for-dev 仓库内容筛选，以下 18 个条目均为**普通开发者今天即可直接使用**（均无需信用卡即开通，或提供永久免费额度）：

1. **Arize AX** – 免费永久额度：25k spans、1GB ingestion/月、15天留存，10 issues/月。无需信用卡，支持自托管 Phoenix。  
2. **Braintrust** – 每周 1,000 条私有评测行。  
3. **Comet Opik** – 开源 LLM 应用评测、测试与部署平台。  
4. **evalship** – 免费私有仓库（2 用户）：5k 事件/月、30 天历史记录；公有仓库免费无限。  
5. **Future AGI** – 免费额度：50GB 存储、2K eval 积分/月、100k AI-gateway 请求/月、1M 文本代理模拟分钟、60 语音模拟分钟，无限项目/席位，支持 BYOK Judge。  
6. **Gonka Broker** – 每月 1M+ 免费 Token，OpenAI 兼容 API，直接对接去中心化 GPU 网络。  
7. **Langfuse** – 免费永久额度：50k 观测/月，全部平台特性开放，支持自托管。  
8. **LangWatch** – 免费额度：1k traces/月、1 个 DSPy 优化器，全部特性开放。  
9. **Latitude** – 免费 starter：20k credits/月、30 天留存，无限座位，MIT 开源。  
10. **Lumenfall.ai** – 图像生成模型 FLUX.1 [schnell] FP8 永久免费无限用量（需注册），其他模型按 provider 价格计费。  
11. **Maxim** – 免费月度 10k logs，prompt playground、simulations、evaluations，支持 BYOK。  
12. **Mediaworkbench.ai** – 100,000 免费字词额度（Azure OpenAI、DeepSeek、Google Gemini），可用于代码生成、深度研究、图像创作。  
13. **onomeo** – 35 款完全免费模型（60 requests/5hrs/用户，池化 450/5hrs 全员共享），每日 check-in 可用大模型（Claude/GPT），额外信用 $5/月起。  
14. **OpenRouter** – 聚合多款免费模型（DeepSeek R1/V3、Llama、Moonshot AI），有速率限制，适合多样化开发需求。  
15. **Pollinations.AI** – 免费图像生成 API，无签名/密钥要求，可直接集成。  
16. **Portkey** – 免费每月 10,000 次请求，LLM 观测套件与 AI 网关。  
17. **Respan** – 免费额度：100k logs、1k scores、5 数据集、2 评估器、10 prompts/月，无需信用卡。  
18. **telemetry.dev** – 免费额度：10k spans/月、7天留存、1 项目、2 位置，无需信用卡，基于 OpenTelemetry。

---

# 3 个最值得马上试的服务 + 上手命令/链接

1. **Langfuse**（全功能开源观测平台）  
   **一句话上手**：`pip install langfuse` 并按照文档将 `LANGFUSE_SECRET_KEY` 注入环境变量，即可在本地或云端捕获 LLM 调用链并可视化。  
   **链接**：https://langfuse.com/

2. **Portkey**（请求计量与 AI 网关）  
   **一句话上手**：`pip install portkey-ai` 使用 `PORTKEY_API_KEY` 初始化客户端，即可在 10,000 次月免费额度内统一路由与记录所有 LLM 调用。  
   **链接**：https://portkey.ai/

3. **Pollinations.AI**（零门槛图像生成）  
   **一句话上手**：直接访问 https://pollinations.ai/ 使用网页界面或 `https://api.pollinations.ai/v1/generate` 调用免费图像 API，无需注册密钥即可生成图片。  
   **链接**：https://pollinations.ai/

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