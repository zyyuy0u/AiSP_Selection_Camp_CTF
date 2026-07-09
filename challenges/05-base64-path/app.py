from flask import Flask, Response


app = Flask(__name__)
FLAG = "AiSP{b4s364_d3c0d3d_s3cr3t_p4th}"
ENCODED_PATH = "L3RoM19oMWRkM25fcjAwbV9hMXNw"
HIDDEN_PATH = "/th3_h1dd3n_r00m_a1sp"


def page(title, body):
    return f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      background: #2a251a;
      color: #d4af37;
      font-family: Georgia, "Times New Roman", "Noto Serif TC", serif;
    }}
    main {{
      width: min(92vw, 900px);
      padding: 52px 28px;
      text-align: center;
      border: 1px solid rgba(212, 175, 55, 0.45);
      border-radius: 8px;
      background: linear-gradient(180deg, rgba(255, 244, 196, 0.08), rgba(20, 17, 12, 0.36));
      box-shadow: 0 26px 90px rgba(0, 0, 0, 0.38);
    }}
    h1 {{
      margin: 0;
      font-size: clamp(42px, 9vw, 86px);
      line-height: 1.12;
      letter-spacing: 0;
      color: #f6d66e;
      text-shadow: 0 3px 0 #5c4618, 0 16px 42px rgba(0, 0, 0, 0.45);
    }}
    p {{
      margin: 22px auto 0;
      max-width: 620px;
      color: #ead58a;
      font-size: 20px;
      line-height: 1.85;
    }}
    .flag-box {{
      margin: 30px auto 0;
      max-width: 680px;
      padding: 22px;
      border: 2px solid #d4af37;
      border-radius: 8px;
      background: rgba(212, 175, 55, 0.14);
      color: #ffe996;
      font-size: 22px;
      line-height: 1.75;
      box-shadow: inset 0 0 28px rgba(212, 175, 55, 0.12);
      word-break: break-word;
    }}
    code {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      color: #fff0a8;
    }}
  </style>
</head>
<body>
  <main>{body}</main>
</body>
</html>"""


@app.route("/")
def index():
    return page(
        "編碼過的祕徑",
        """<h1>資安的第一步是 CTF</h1>
<p>真正的入口有時不會用明文出現。讀懂線索，才能走進下一個房間。</p>""",
    )


@app.route("/robots.txt")
def robots():
    return Response(f"User-agent: *\nDisallow: {ENCODED_PATH}\n", mimetype="text/plain")


@app.route(HIDDEN_PATH)
def hidden_room():
    return page(
        "你已成功找到了 Flag",
        f"""<h1>你已成功找到了 Flag</h1>
<div class="flag-box"><div>你已成功找到了 Flag</div><code>{FLAG}</code></div>""",
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
