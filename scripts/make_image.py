"""用 Pollinations 免费接口生成一张图（免 Key，失败自动重试）。"""
import os, sys, time, urllib.parse, urllib.request

PROMPT = os.environ.get("PROMPT", "a red panda astronaut riding a rocket, cinematic, highly detailed")
SEED = os.environ.get("SEED", "1")
OUT = os.environ.get("OUT", "image.jpg")
URL = ("https://image.pollinations.ai/prompt/" + urllib.parse.quote(PROMPT)
       + f"?width=1024&height=1024&model=flux&nologo=true&seed={SEED}")

for i in range(1, 6):
    try:
        req = urllib.request.Request(URL, headers={"User-Agent": "free-ai-image/1.0"})
        with urllib.request.urlopen(req, timeout=180) as f:
            data = f.read()
        if data[:2] == b"\xff\xd8":
            open(OUT, "wb").write(data)
            print(f"已生成 {OUT}  {len(data)} bytes")
            sys.exit(0)
        print("第 %d 次：非图片响应 %r" % (i, data[:120]))
    except Exception as e:
        print("第 %d 次失败: %r" % (i, e))
    print("60 秒后重试（免费接口限速）")
    time.sleep(60)
print("::error::生成失败")
sys.exit(1)
