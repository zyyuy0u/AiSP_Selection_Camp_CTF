# -*- coding: utf-8 -*-
"""
AiSP 資安營隊 — CTFd 一次性初始化 seed。
在 CTFd 啟動後執行：完成 setup（若尚未）、設繁中、建立 5 題（含 flag、兩個提示 cost 5/8、參考連結、連線資訊）。
本腳本可重複執行（idempotent）：已完成 setup 就跳過；已存在同名題目就跳過該題。

環境變數：
  CTFD_URL         CTFd 基底網址（預設 http://ctfd:8000，docker-compose 內部）
  ADMIN_NAME       管理者帳號（預設 admin）
  ADMIN_PASSWORD   管理者密碼（預設 AiSPadmin2026!）
  ADMIN_EMAIL      管理者信箱（預設 admin@aisp.local）
  CHALLENGE_HOST   學員存取題目容器的主機（內網請設為伺服器 LAN IP；預設 127.0.0.1）
"""
import os
import re
import sys
import time

import requests

CTFD_URL = os.environ.get("CTFD_URL", "http://ctfd:8000").rstrip("/")
ADMIN_NAME = os.environ.get("ADMIN_NAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "AiSPadmin2026!")
ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@aisp.local")
CHALLENGE_HOST = os.environ.get("CHALLENGE_HOST", "127.0.0.1")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from challenges_data import CHALLENGES, LEARN_PORT  # noqa: E402

NONCE_RE = re.compile(r"'csrfNonce':\s*\"([0-9a-f]+)\"")


def get_nonce(session, path):
    r = session.get(CTFD_URL + path)
    m = NONCE_RE.search(r.text)
    return m.group(1) if m else None


def wait_for_ctfd():
    for _ in range(60):
        try:
            r = requests.get(CTFD_URL + "/", timeout=3)
            if r.status_code < 500:
                return True
        except requests.RequestException:
            pass
        time.sleep(2)
    print("!! CTFd 無法連線，放棄", flush=True)
    sys.exit(1)


def is_setup_done(session):
    # /setup 在完成後會 302 導向 /
    r = session.get(CTFD_URL + "/setup", allow_redirects=False)
    return r.status_code in (301, 302)


def do_setup(session):
    n = get_nonce(session, "/setup")
    data = {
        "ctf_name": "AiSP 甄選營隊 CTF",
        "ctf_description": "AiSP 資安入門營隊實戰平台",
        "user_mode": "users",
        "name": ADMIN_NAME,
        "email": ADMIN_EMAIL,
        "password": ADMIN_PASSWORD,
        "ctf_theme": "core",
        "theme_color": "",
        "verify_emails": "false",
        "team_size": "",
        "challenge_visibility": "public",
        "account_visibility": "public",
        "score_visibility": "public",
        "registration_visibility": "public",
        "start": "",
        "end": "",
        "social_shares": "true",
        "nonce": n,
        "_submit": "Finish",
    }
    r = session.post(CTFD_URL + "/setup", data=data, allow_redirects=False)
    print(f"[setup] POST -> {r.status_code}", flush=True)


def login(session):
    n = get_nonce(session, "/login")
    r = session.post(
        CTFD_URL + "/login",
        data={"name": ADMIN_NAME, "password": ADMIN_PASSWORD, "nonce": n},
        allow_redirects=False,
    )
    print(f"[login] -> {r.status_code}", flush=True)


def api_headers(session):
    return {"CSRF-Token": get_nonce(session, "/challenges"), "Content-Type": "application/json"}


def set_locale(session, headers):
    r = session.patch(CTFD_URL + "/api/v1/configs", json={"default_locale": "zh_Hant_TW"}, headers=headers)
    print(f"[locale] zh_Hant_TW -> {r.status_code}", flush=True)


def build_desc(ch):
    """依目前的 CHALLENGE_HOST 組出題目網址（connection_info）與含站內學習連結的描述。"""
    conn = f"http://{CHALLENGE_HOST}:{ch['port']}"
    learn_url = f"http://{CHALLENGE_HOST}:{LEARN_PORT}{ch['learn_path']}"
    desc = (
        ch["description"]
        + "\n\n---\n"
        + f"🔗 **題目網址**： {conn}\n\n"
        + f"📚 **參考學習資源（站內）**： [{ch['ref_title']}]({learn_url})"
    )
    return conn, desc


def existing_challenges(session):
    """回傳 {題目名稱: id}，供判斷是否已存在、以及更新用。"""
    r = session.get(CTFD_URL + "/api/v1/challenges?view=admin")
    try:
        return {c["name"]: c["id"] for c in r.json().get("data", [])}
    except Exception:
        return {}


def update_challenge(session, headers, cid, ch):
    """已存在的題目：依目前 CHALLENGE_HOST 更新題目網址、站內學習連結與分數
    （改了 .env 的 IP 再重跑 seed，題目裡顯示的 IP 就會跟著改）。"""
    conn, desc = build_desc(ch)
    r = session.patch(
        CTFD_URL + f"/api/v1/challenges/{cid}",
        json={"connection_info": conn, "description": desc, "value": ch["value"]},
        headers=headers,
    )
    print(
        f"[chal] {ch['name']} (id {cid}) 已存在 → 更新網址/連結/分數 [{r.status_code}]",
        flush=True,
    )


def create_challenge(session, headers, ch):
    conn, desc = build_desc(ch)
    payload = {
        "name": ch["name"],
        "category": ch["category"],
        "description": desc,
        "connection_info": conn,
        "value": ch["value"],
        "state": "visible",
        "type": "standard",
    }
    r = session.post(CTFD_URL + "/api/v1/challenges", json=payload, headers=headers)
    r.raise_for_status()
    cid = r.json()["data"]["id"]
    print(f"[chal] {ch['name']} -> id {cid}", flush=True)

    r = session.post(
        CTFD_URL + "/api/v1/flags",
        json={"challenge_id": cid, "content": ch["flag"], "type": "static"},
        headers=headers,
    )
    print(f"   [flag] -> {r.status_code}", flush=True)

    for h in ch["hints"]:
        r = session.post(
            CTFD_URL + "/api/v1/hints",
            json={
                "challenge_id": cid,
                "content": h["content"],
                "cost": h["cost"],
                "title": h.get("title"),
            },
            headers=headers,
        )
        print(f"   [hint cost {h['cost']}] -> {r.status_code}", flush=True)


def main():
    wait_for_ctfd()
    s = requests.Session()
    if is_setup_done(s):
        print("[setup] 已完成，略過", flush=True)
    else:
        do_setup(s)
    login(s)
    headers = api_headers(s)
    set_locale(s, headers)

    have = existing_challenges(s)
    for ch in CHALLENGES:
        if ch["name"] in have:
            # 已存在 → 依目前 CHALLENGE_HOST 更新網址/連結/分數（不重建 flag/提示）
            update_challenge(s, headers, have[ch["name"]], ch)
        else:
            create_challenge(s, headers, ch)

    print("[done] AiSP CTFd 初始化完成", flush=True)


if __name__ == "__main__":
    main()
