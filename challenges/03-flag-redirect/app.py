from flask import Flask, Response


app = Flask(__name__)
FLAG = "AiSP{cur1_s33s_wh4t_br0ws3r_h1d3s}"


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
      background: radial-gradient(circle at top, #27324a 0%, #10131a 62%);
      color: #f4f7fb;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }}
    main {{
      width: min(92vw, 620px);
      padding: 38px;
      text-align: center;
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.18);
      border-radius: 8px;
      box-shadow: 0 24px 80px rgba(0, 0, 0, 0.34);
    }}
    h1 {{ margin: 0 0 12px; font-size: 44px; letter-spacing: 0; }}
    p {{ margin: 0 auto 28px; max-width: 480px; line-height: 1.8; color: #d9e2ef; }}
    a {{
      display: inline-block;
      padding: 14px 22px;
      border-radius: 6px;
      background: #7dd3fc;
      color: #07131d;
      text-decoration: none;
      font-weight: 900;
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
        "眨眼就消失",
        """<h1>眨眼就消失</h1>
<p>按下按鈕取得旗標。畫面可能太快，請留意每一個回應。</p>
<a href="/flag.php">Get The Flag</a>""",
    )


@app.route("/flag.php")
def flag_redirect():
    flag_html = f"""<!doctype html>
<html lang="zh-Hant">
<head><meta charset="utf-8"><title>旗標回應</title></head>
<body><p>{FLAG}</p></body>
</html>"""
    return Response(flag_html, status=302, headers={"Location": "/"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
