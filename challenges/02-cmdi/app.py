import subprocess

from flask import Flask, render_template_string, request


app = Flask(__name__)


PAGE = """
<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>命令接龍</title>
</head>
<body style="margin:0; background:#111827; color:#e5e7eb; font-family:Arial, 'Noto Sans TC', sans-serif;">
  <main style="min-height:100vh; display:flex; align-items:center; justify-content:center; padding:32px 16px; box-sizing:border-box;">
    <section style="width:100%; max-width:820px;">
      <header style="margin-bottom:22px;">
        <p style="margin:0 0 8px; color:#38bdf8; font-size:14px; font-weight:700;">網路連線診斷工具</p>
        <h1 style="margin:0; font-size:34px; line-height:1.2; letter-spacing:0;">命令接龍</h1>
        <p style="margin:12px 0 0; color:#cbd5e1; line-height:1.7;">輸入主機位址後，系統會執行一次 ping 檢查並顯示診斷結果。</p>
      </header>

      <form method="post" action="/" style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:18px;">
        <label for="host" style="width:100%; color:#f8fafc; font-size:15px; font-weight:700;">主機位址</label>
        <input id="host" name="host" value="{{ host }}" placeholder="例如：127.0.0.1" autocomplete="off" style="flex:1 1 260px; min-width:0; padding:13px 14px; border:1px solid #334155; border-radius:8px; background:#0f172a; color:#f8fafc; font-size:16px; outline:none; box-sizing:border-box;">
        <button type="submit" style="flex:0 0 auto; padding:13px 18px; border:0; border-radius:8px; background:#22c55e; color:#052e16; font-size:16px; font-weight:800; cursor:pointer;">開始診斷</button>
      </form>

      {% if command %}
      <div style="margin-bottom:12px; padding:12px 14px; border:1px solid #334155; border-radius:8px; background:#0b1220; color:#93c5fd; overflow:auto;">
        <span style="color:#94a3b8;">執行指令：</span><code style="font-family:Menlo, Consolas, monospace;">{{ command }}</code>
      </div>
      {% endif %}

      <section style="border:1px solid #334155; border-radius:8px; background:#020617; overflow:hidden;">
        <div style="padding:10px 14px; border-bottom:1px solid #334155; color:#cbd5e1; font-size:14px;">診斷輸出</div>
        <pre style="min-height:210px; margin:0; padding:16px; white-space:pre-wrap; word-break:break-word; color:#d1fae5; font-family:Menlo, Consolas, monospace; font-size:14px; line-height:1.55;">{{ output }}</pre>
      </section>
    </section>
  </main>
</body>
</html>
"""


def run_ping(user_input: str) -> tuple[str, str]:
    cmd = "ping -c 1 " + user_input
    try:
        completed = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=5,
        )
        output = completed.stdout + completed.stderr
    except subprocess.TimeoutExpired as exc:
        output = (exc.stdout or "") + (exc.stderr or "") + "\n指令執行逾時。"
    return cmd, output


@app.route("/", methods=["GET", "POST"])
@app.route("/ping", methods=["POST"])
def index():
    host = request.form.get("host", "")
    command = ""
    output = "尚未執行診斷。"

    if request.method == "POST":
        command, output = run_ping(host)
        if not output.strip():
            output = "指令沒有輸出。"

    return render_template_string(PAGE, host=host, command=command, output=output)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
