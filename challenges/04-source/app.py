from flask import Flask


app = Flask(__name__)
FLAG = "AiSP{v13w_s0urc3_r3v3als_4ll}"


@app.route("/")
def index():
    return f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>藏在字裡行間</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      background: #f7f4ee;
      color: #263238;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }}
    main {{
      width: min(92vw, 720px);
      padding: 42px;
      background: #fffdf8;
      border: 1px solid #ded6c8;
      border-radius: 8px;
      box-shadow: 0 20px 60px rgba(38, 50, 56, 0.12);
    }}
    h1 {{ margin: 0 0 14px; font-size: 42px; letter-spacing: 0; }}
    p {{ margin: 0; line-height: 1.85; color: #516069; font-size: 18px; }}
    .notice {{
      margin-top: 28px;
      padding: 16px;
      border-left: 5px solid #8a6f42;
      background: #f0e7d6;
      color: #3b3326;
      font-weight: 700;
    }}
  </style>
</head>
<body>
  <main>
    <h1>藏在字裡行間</h1>
    <p>歡迎來到 AiSP 練習場。畫面上的文字看起來很普通，但網頁本身保存了更多資訊。</p>
    <div class="notice">有些線索不會直接顯示在畫面上。</div>
    <div style="display:none" data-flag="{FLAG}">隱藏資料</div>
  </main>
</body>
</html>"""


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
