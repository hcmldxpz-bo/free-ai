"""抓 free-for-dev 的 Generative AI 板块 + 用 OpenRouter 免费模型生成中文摘要。"""
import os, re, sys, json, urllib.request

FF = "https://raw.githubusercontent.com/ripienaar/free-for-dev/master/README.md"
MODEL = "nvidia/nemotron-3.5-lightning:free"
KEY = os.environ.get("OPENROUTER_API_KEY", "").strip()


def fetch(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": "free-ai-digest/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as f:
        return f.read()


def pollinations_summary(prompt):
    """Pollinations 文本接口，免 Key，OpenAI 兼容。"""
    payload = {"model": "openai",
               "messages": [{"role": "user", "content": prompt}],
               "max_tokens": 2000}
    req = urllib.request.Request(
        "https://text.pollinations.ai/openai",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 "User-Agent": "free-ai-digest/1.0"},
    )
    with urllib.request.urlopen(req, timeout=120) as f:
        d = json.load(f)
    return d["choices"][0]["message"].get("content") or ""


def main():
    try:
        md = fetch(FF).decode("utf-8", "ignore")
    except Exception as e:
        print("::error::抓取 free-for-dev 失败: %r" % (e,))
        return 1

    m = re.search(r"^## Generative AI\s*$(.*?)^## ", md, re.S | re.M)
    section = m.group(1) if m else ""
    items = re.findall(r"^  \* \[(.+?)\]\((.+?)\)\s*-?\s*(.*)$", section, re.M)
    lines = []
    for name, url, desc in items:
        lines.append(f"- {name} — {url} — {desc.strip()}")
    body = "\n".join(lines)
    count = len(items)
    print("Generative AI 条目数: %d" % count)

    out = ["# 免费 AI 服务每日汇总", "", f"日期：{__import__('datetime').date.today()}",
           f"清单条目数：{count}", ""]

    if not KEY:
        # 没配 OpenRouter key 就退到 Pollinations 文本接口（同样免 Key）
        try:
            text = pollinations_summary(prompt)
            out += ["## AI 摘要", "", "> 摘要引擎：Pollinations 文本接口（免 Key）", "", text, "", "---", "", "## 原始清单", "", body]
            open("digest.md", "w", encoding="utf-8").write("\n".join(out))
            open("ai-section.md", "w", encoding="utf-8").write(body)
            return 0
        except Exception as e:
            print("::warning::Pollinations 摘要失败: %r" % (e,))
            out += ["> 未配置 OPENROUTER_API_KEY，且 Pollinations 摘要失败：%r" % (e,),
                   "", "## Generative AI 清单", "", body]
            open("digest.md", "w", encoding="utf-8").write("\n".join(out))
            return 0

    prompt = (
        "下面是 free-for-dev 仓库里 Generative AI 板块的免费服务清单（Markdown 原文片段）。\n"
        "请用简体中文回答：\n"
        "1) 哪些条目普通开发者今天就能用起来；\n"
        "2) 每条一句话说明免费额度的关键点（速率/数量/是否需要卡）；\n"
        "3) 挑 3 个最值得马上试的，各写一句上手命令或链接。\n"
        "严禁编造清单里没有的服务名，不要输出与服务无关的内容。\n\n"
        + body[:6000]
    )
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 2000,
        "reasoning": {"effort": "none"},
    }
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": "Bearer " + KEY,
                 "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as f:
            d = json.load(f)
        text = d["choices"][0]["message"].get("content") or ""
        usage = d.get("usage") or {}
        print("模型: %s  tokens: %s  cost: %s" % (d.get("model"), usage.get("total_tokens"), usage.get("cost")))
    except Exception as e:
        print("::warning::OpenRouter 调用失败: %r" % (e,))
        text = "（AI 摘要生成失败：%r）" % (e,)

    out += ["## AI 摘要", "", text, "", "---", "", "## 原始清单", "", body]
    open("digest.md", "w", encoding="utf-8").write("\n".join(out))
    open("ai-section.md", "w", encoding="utf-8").write(body)
    return 0


if __name__ == "__main__":
    sys.exit(main())
