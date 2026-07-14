from flask import Flask, make_response, request


app = Flask(__name__)
FLAG = "AiSP{c00k13_t4mp3r_m4k3s_m3_4dm1n}"


def page(title, body, accent="#67e8f9"):
    return f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>餅乾裡的身分</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      background:
        radial-gradient(circle at top left, rgba(103, 232, 249, 0.16), transparent 34rem),
        linear-gradient(135deg, #08111f 0%, #101827 52%, #050812 100%);
      color: #ecfeff;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }}
    main {{
      width: min(92vw, 760px);
      padding: 42px;
      background: rgba(15, 23, 42, 0.92);
      border: 1px solid rgba(103, 232, 249, 0.28);
      border-radius: 8px;
      box-shadow: 0 24px 70px rgba(0, 0, 0, 0.35);
    }}
    .kicker {{
      margin: 0 0 10px;
      color: {accent};
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-weight: 700;
    }}
    h1 {{ margin: 0 0 14px; font-size: 42px; letter-spacing: 0; }}
    p {{ margin: 0; line-height: 1.85; color: #b6d7e1; font-size: 18px; }}
    .status {{
      margin-top: 28px;
      padding: 18px;
      border-left: 5px solid {accent};
      background: rgba(8, 17, 31, 0.8);
      color: #f8fafc;
      font-weight: 700;
      overflow-wrap: anywhere;
    }}
    code {{
      color: #fef3c7;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    }}
  </style>
</head>
<body>
  <main>
    <p class="kicker">AiSP Web Challenge</p>
    <h1>餅乾裡的身分</h1>
    <p>這個網站會記住你目前的身分，並依照收到的身分資料顯示不同頁面。</p>
    {body}
  </main>
</body>
</html>"""


@app.route("/")
def index():
    admin = request.cookies.get("admin")

    if admin == "True":
        return page(
            "管理員頁面",
            f"""
            <div class="status">
              管理員頁面<br>
              歡迎回來，管理員。<br>
              FLAG：<code>{FLAG}</code>
            </div>
            """,
            accent="#86efac",
        )

    body = """
    <div class="status">
      一般使用者頁面<br>
      你目前是一般使用者（admin=False）。
    </div>
    """
    resp = make_response(page("一般使用者頁面", body))
    if admin is None:
        resp.set_cookie("admin", "False")
    return resp


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
