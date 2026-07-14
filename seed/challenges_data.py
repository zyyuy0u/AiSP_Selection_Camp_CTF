# -*- coding: utf-8 -*-
"""
AiSP 資安營隊 — 6 題的 CTFd metadata（seed 用）。
分類統一為 Web（不分子類）。提示皆為「引導式」——只指方向與觀念，
嚴禁直接寫出 payload / 指令 / 答案。
每題：名稱、分數(固定20)、對外 port、參考學習連結、描述、flag、兩個提示(cost 5/8)。
"""

CATEGORY = "Web"

# 自架學習網站的對外 port（站內教學，不連外部網站）
LEARN_PORT = 8110

CHALLENGES = [
    {
        "name": "萬能鑰匙",
        "category": CATEGORY,
        "value": 20,
        "port": 8101,
        "ref_title": "SQL Injection 教學",
        "learn_path": "/sqli",
        "flag": "AiSP{5QL_1nj3ct10n_m4st3r_k3y}",
        "description": (
            "這個登入系統看起來固若金湯，但它處理你輸入的方式也許沒那麼安全。\n\n"
            "有沒有辦法在**不知道密碼**的情況下，直接以 admin 身分登入呢？"
        ),
        "hints": [
            {"cost": 5, "title": "提示一", "content":
                "這個登入功能會把你輸入的帳號、密碼，原封不動地拼進資料庫的查詢語句裡。\n"
                "當你的輸入本身就包含資料庫語法的特殊字元時，查詢的邏輯就有機會被你改寫。\n"
                "先做個小實驗：在欄位裡放一個單引號 `'`，觀察系統的反應。"},
            {"cost": 8, "title": "提示二", "content":
                "你的目標有兩個：讓查詢的判斷條件『永遠成立』，同時讓密碼那段比對失去作用。\n"
                "想想看：SQL 裡有沒有辦法讓某一行後面的內容『被當成註解、不再執行』？\n"
                "方向對了，就能不靠密碼登入。"},
        ],
    },
    {
        "name": "命令接龍",
        "category": CATEGORY,
        "value": 20,
        "port": 8102,
        "ref_title": "OS 命令注入教學",
        "learn_path": "/command-injection",
        "flag": "AiSP{c0mm4nd_1nj3ct10n_rc3_pwn3d}",
        "description": (
            "這是一個「網路連線診斷工具」，輸入主機位址，它就會幫你 ping 一下、回報結果。\n\n"
            "但它是怎麼執行這個 ping 的呢？如果它太老實地相信你的輸入……\n\n"
            "也許你能讓這台伺服器，替你多做一點『不在原本計畫裡』的事。"
        ),
        "hints": [
            {"cost": 5, "title": "提示一", "content":
                "這個工具會把你輸入的主機位址，交給作業系統的 shell（命令列）去執行。\n"
                "如果輸入沒有被好好過濾，你也許能讓 shell 不只是 ping，還順便多做一件事。\n"
                "先想：在命令列裡，怎麼讓『一行』依序執行『兩個』命令？"},
            {"cost": 8, "title": "提示二", "content":
                "在 shell 裡，有一些『分隔符號』可以把多個命令串起來依序執行。\n"
                "試著在正常的主機位址後面，接上一段屬於你自己的命令。\n"
                "第一步先設法『列出目前目錄裡有哪些檔案』——flag 就安靜地躺在其中一個檔案裡。"},
        ],
    },
    {
        "name": "眨眼就消失",
        "category": CATEGORY,
        "value": 40,
        "port": 8103,
        "ref_title": "HTTP 轉址與 curl 教學",
        "learn_path": "/http-redirect",
        "flag": "AiSP{cur1_s33s_wh4t_br0ws3r_h1d3s}",
        "description": (
            "頁面上有一顆「Get The Flag」按鈕，但按下去好像什麼都沒發生。\n\n"
            "其實 flag 有出現過，只是瀏覽器「太聽話」了，你根本來不及看到。\n\n"
            "到底發生了什麼事？"
        ),
        "hints": [
            {"cost": 5, "title": "提示一", "content":
                "按下按鈕時，其實有一個請求送出、也收到了回應——但那個回應立刻叫瀏覽器『跳去別頁』，\n"
                "所以你看不到它的內容。打開開發者工具（F12）的 Network（網路）分頁，\n"
                "再按一次按鈕，仔細看那個被跳過的請求。"},
            {"cost": 8, "title": "提示二", "content":
                "瀏覽器會自動『跟隨』伺服器的轉址指示，所以內容一閃就沒了。\n"
                "但有些命令列工具，預設**不會**自動跟隨轉址——它會忠實地把原始回應顯示給你。\n"
                "換這種工具，直接對那個請求打一次看看。"},
        ],
    },
    {
        "name": "藏在字裡行間",
        "category": CATEGORY,
        "value": 20,
        "port": 8104,
        "ref_title": "檢視原始碼與開發者工具教學",
        "learn_path": "/view-source",
        "flag": "AiSP{v13w_s0urc3_r3v3als_4ll}",
        "description": (
            "這是一個看起來平凡無奇的頁面，畫面上找不到任何 flag。\n\n"
            "但網頁「畫面上看到的」和「原始碼裡寫的」不一定一樣——\n\n"
            "有些東西被刻意藏了起來，沒有顯示出來，但它其實一直都在。"
        ),
        "hints": [
            {"cost": 5, "title": "提示一", "content":
                "flag 沒有顯示在畫面上，但它就寫在這個頁面的原始碼裡。\n"
                "按 F12 打開開發者工具，看看 Elements（元素）分頁裡完整的 HTML 結構。"},
            {"cost": 8, "title": "提示二", "content":
                "特別留意兩類地方：一是被設定成『不顯示』的元素；\n"
                "二是元素上那些自訂的、平常不會出現在畫面上的屬性。\n"
                "flag 就安靜地待在其中之一。"},
        ],
    },
    {
        "name": "編碼過的祕徑",
        "category": CATEGORY,
        "value": 20,
        "port": 8105,
        "ref_title": "Base64 編碼教學",
        "learn_path": "/base64",
        "flag": "AiSP{b4s364_d3c0d3d_s3cr3t_p4th}",
        "description": (
            "「資安的第一步是 CTF」。\n\n"
            "這個網站的 robots.txt 藏了一段看起來像亂碼的字串——但那不是亂碼。\n\n"
            "把它還原成原本的樣子，你就會找到通往 flag 的祕密路徑。"
        ),
        "hints": [
            {"cost": 5, "title": "提示一", "content":
                "先看看網站根目錄的 `/robots.txt`。\n"
                "裡面被擋下的那一段，不是隨機字元，而是一種很常見、可以『雙向還原』的編碼\n"
                "（注意：它是編碼，不是加密）。"},
            {"cost": 8, "title": "提示二", "content":
                "認出那是哪一種編碼之後，把它還原成原本的文字，你會得到一個網址路徑。\n"
                "直接在瀏覽器訪問那個路徑，flag 就在那裡等你。"},
        ],
    },
    {
        "name": "餅乾裡的身分",
        "category": CATEGORY,
        "value": 20,
        "port": 8106,
        "ref_title": "Cookie 與前端信任教學",
        "learn_path": "/cookie",
        "flag": "AiSP{c00k13_t4mp3r_m4k3s_m3_4dm1n}",
        "description": (
            "這個系統會記住你是誰，但它是靠什麼記住的？\n\n"
            "如果那個「記號」其實握在你自己手上……\n\n"
            "也許你能讓它把你當成管理員。"
        ),
        "hints": [
            {"cost": 5, "title": "提示一", "content":
                "伺服器怎麼判斷你是不是管理員？它把一個小東西交給你的瀏覽器保管。\n"
                "打開開發者工具（F12）的 Application / 儲存分頁，看看這個網站存了什麼 cookie、它的值是什麼。"},
            {"cost": 8, "title": "提示二", "content":
                "伺服器完全相信瀏覽器送回來的那個值，沒有在後端再驗證一次。\n"
                "如果那個值看起來像一個「是／否」的開關，把它反過來、再重新整理頁面，看看會發生什麼。"},
        ],
    },
]
