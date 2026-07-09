import sqlite3

from flask import Flask, request


app = Flask(__name__)
FLAG = "AiSP{5QL_1nj3ct10n_m4st3r_k3y}"


def init_db():
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    conn.execute("INSERT INTO users (username, password) VALUES ('admin', 'correct-horse-battery-staple')")
    conn.commit()
    return conn


DB = init_db()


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
      background: linear-gradient(135deg, #101820 0%, #1f3b4d 55%, #f2aa4c 100%);
      color: #f8fbff;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }}
    main {{
      width: min(92vw, 440px);
      padding: 32px;
      background: rgba(9, 18, 26, 0.88);
      border: 1px solid rgba(255, 255, 255, 0.18);
      border-radius: 8px;
      box-shadow: 0 24px 80px rgba(0, 0, 0, 0.35);
    }}
    h1 {{ margin: 0 0 8px; font-size: 32px; letter-spacing: 0; }}
    p {{ line-height: 1.7; color: #dce8f2; }}
    label {{ display: block; margin-top: 18px; font-weight: 700; color: #f6c56b; }}
    input {{
      width: 100%;
      margin-top: 8px;
      padding: 12px 14px;
      border: 1px solid #8aa0ad;
      border-radius: 6px;
      background: #f8fbff;
      color: #12202a;
      font-size: 16px;
    }}
    button {{
      width: 100%;
      margin-top: 24px;
      padding: 13px 16px;
      border: 0;
      border-radius: 6px;
      background: #f2aa4c;
      color: #101820;
      font-size: 17px;
      font-weight: 800;
      cursor: pointer;
    }}
    .error {{ color: #ffb4a8; font-weight: 700; }}
    .flag {{
      margin-top: 18px;
      padding: 16px;
      border: 1px solid #f2aa4c;
      border-radius: 6px;
      background: rgba(242, 170, 76, 0.12);
      color: #fff3d4;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      word-break: break-word;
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
        "萬能鑰匙",
        """<h1>萬能鑰匙</h1>
<p>這是一扇只讓管理員進入的門。輸入帳號與密碼，試著通過驗證。</p>
<form method="post" action="/login">
  <label for="username">帳號</label>
  <input id="username" name="username" autocomplete="off" required>
  <label for="password">密碼</label>
  <input id="password" name="password" type="password" required>
  <button type="submit">登入</button>
</form>""",
    )


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    row = DB.execute(query).fetchone()
    if row:
        return page(
            "登入成功",
            f"""<h1>歡迎 admin</h1>
<p>你找到可以打開後台的萬能鑰匙了。</p>
<div class="flag">{FLAG}</div>""",
        )
    return page(
        "登入失敗",
        """<h1>萬能鑰匙</h1>
<p class="error">帳號或密碼錯誤</p>
<form method="post" action="/login">
  <label for="username">帳號</label>
  <input id="username" name="username" autocomplete="off" required>
  <label for="password">密碼</label>
  <input id="password" name="password" type="password" required>
  <button type="submit">重新登入</button>
</form>""",
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
