# AiSP 資安營隊 — 5 個漏洞題目 Web App 規格

## 通用要求（所有 5 題都適用）
- 技術棧：Python 3.11 + Flask（統一，勿用其他語言）。每題一個獨立資料夾與獨立 Dockerfile。
- 目標對象：資安入門營隊學員，題目要**乾淨、可靠、漏洞明確可重現**，不要有非預期解或雜訊。
- Flag 格式一律 `AiSP{...}`，寫死在程式中（見各題）。
- 每題 Flask app 監聽 `0.0.0.0:5000`（容器內固定 5000，對外 port 由 docker-compose 映射，勿在 app 內寫死對外 port）。
- 全繁體中文 UI。題目頁面要有基本美感（乾淨、與該題主題相符），但**不要**引入外部 CDN／字型（純內網，離線可運行）。用 inline `<style>`。
- 每個資料夾需含：`app.py`、`requirements.txt`（內容：`flask`）、`Dockerfile`。
- Dockerfile 範本：
  ```
  FROM python:3.11-slim
  WORKDIR /app
  COPY requirements.txt .
  RUN pip install --no-cache-dir -r requirements.txt
  COPY . .
  EXPOSE 5000
  CMD ["python", "app.py"]
  ```
- 不要寫 docker-compose（那由主控在 Phase 3 統一處理）。只交付各題 app + Dockerfile。
- 每個資料夾放一個 `README.md`：一句題目主題、完整攻擊路徑、預期 flag、驗證用的 curl 指令。

---

## 題目 1 — 資料夾 `challenges/01-sqli/`
- **主題名稱（顯示用）**：萬能鑰匙
- **漏洞**：登入表單 SQL Injection（authentication bypass）。
- **實作**：
  - 首頁 `/` 是一個登入頁（帳號、密碼兩個欄位 + 登入按鈕），POST 到 `/login`。
  - 後端用 **sqlite3**，建一張 users 表，至少一筆 `admin`。查詢**必須用字串拼接**（故意漏洞）：
    `SELECT * FROM users WHERE username='<u>' AND password='<p>'`。
  - 若查詢有回傳列 → 視為登入成功，顯示歡迎 admin + flag。
  - 正解：帳號輸入 `' OR 1=1 -- `（後面空格），密碼隨便 → 登入成功看到 flag。
  - 正常錯誤帳密 → 顯示「帳號或密碼錯誤」。
- **Flag**：`AiSP{5QL_1nj3ct10n_m4st3r_k3y}`

## 題目 2 — 資料夾 `challenges/02-robots/`
- **主題名稱**：機器人不想讓你看的
- **漏洞**：`robots.txt` 洩漏隱藏路徑 + flag 藏在頁面原始碼註解。
- **實作**：
  - `/` 首頁：普通歡迎頁。
  - `/robots.txt`：內容含 `User-agent: *` 與 `Disallow: /hidden`。
  - `/hidden`：頁面**可見文字**只顯示大大的「這邊什麼都沒有..」；但 HTML 原始碼裡有一段註解 `<!-- flag: AiSP{...} -->`（看網頁原始碼／檢視原始碼才看得到）。
  - 攻擊路徑：看 `/robots.txt` → 發現 `/hidden` → 訪問 → 檢視原始碼 → 看到 flag。
- **Flag**：`AiSP{r0b0t5_txt_l34ks_h1dd3n_p4th}`

## 題目 3 — 資料夾 `challenges/03-flag-redirect/`
- **主題名稱**：眨眼就消失
- **漏洞**：`/flag.php` 回應 body 含 flag，但同時 302 導回 `/`，瀏覽器跟隨導向後看不到 flag；用 curl（不加 -L）才看得到。
- **實作**：
  - `/` 首頁有一個「Get The Flag」按鈕，按下去（GET `/flag.php`）。
  - Flask 路由 `@app.route('/flag.php')`：回應**必須先在 body 寫出 flag 文字**，同時設定 `302` 狀態碼 + `Location: /` header（即 body 有內容但瀏覽器會立刻跳走）。務必確保 `curl http://host:port/flag.php`（不帶 -L）能在輸出看到 flag。
  - 攻擊路徑：devtools Network 看到 `/flag.php` 的 302 紀錄 → 改用 `curl` 直接存取 `/flag.php` → 看到 flag。
- **Flag**：`AiSP{cur1_s33s_wh4t_br0ws3r_h1d3s}`
- **注意**：Flask 中要讓 body 與 302 並存，可用 `Response(flag_html, status=302, headers={'Location':'/'})`。務必實測 curl 看得到。

## 題目 4 — 資料夾 `challenges/04-source/`
- **主題名稱**：藏在字裡行間
- **漏洞**：flag 直接藏在網頁原始碼（devtools／檢視原始碼可見），畫面上看不到。
- **實作**：
  - `/` 首頁：一個看起來普通的頁面（例如「歡迎來到 AiSP 練習場」）。
  - flag 藏在原始碼中，用**與題 2 不同的手法**以求變化：放在一個 `display:none` 的隱藏元素中，或一個 HTML 屬性（如 `<div data-flag="AiSP{...}">`）。不要用註解（跟題 2 區隔）。
  - 攻擊路徑：開 devtools／檢視原始碼 → 在 DOM 中找到 flag。
- **Flag**：`AiSP{v13w_s0urc3_r3v3als_4ll}`

## 題目 5 — 資料夾 `challenges/05-base64-path/`
- **主題名稱**：編碼過的祕徑
- **參考**：本題參考 `Na2CO32/CTF115` 的 UI 與手法（深金黃色 `#2a251a` 底 + 金色 `#d4af37` 襯線字，首頁大標「資安的第一步是 CTF」風格；flag 用金色 flag-box 呈現）。
- **漏洞**：`robots.txt` 的 Disallow 放一段 **base64 編碼的隱藏路徑**；解碼後訪問該路徑即得 flag。
- **實作**：
  - `/` 首頁：沿用參考的金色美學，大標語。
  - `/robots.txt`：`User-agent: *` + `Disallow: <base64>`，其中 `<base64>` 是隱藏路徑 `/th3_h1dd3n_r00m_a1sp` 的 base64 編碼。**你必須自己算出正確 base64 並在 README 附上解碼驗證**（`echo <base64> | base64 -d` 要等於該路徑）。
  - 隱藏路徑頁面：金色 flag-box 顯示「你已成功找到了 Flag」+ flag。
  - 攻擊路徑：看 `/robots.txt` → 看到 base64 → 解碼得路徑 → 訪問 → 得 flag。
- **Flag**：`AiSP{b4s364_d3c0d3d_s3cr3t_p4th}`

---

## 交付後的驗收條件（每題都要能通過，實作時請自測）
1. `docker build` 該題資料夾成功。
2. 容器跑起來後，用 curl 走一遍正解路徑能拿到對應 flag：
   - 題1：`curl -s 'http://H:P/login' --data-urlencode "username=' OR 1=1 -- " --data-urlencode "password=x"` 回應含 flag。
   - 題2：`curl -s http://H:P/robots.txt` 含 `/hidden`；`curl -s http://H:P/hidden` 原始碼含 flag。
   - 題3：`curl -s http://H:P/flag.php` （不加 -L）輸出含 flag；且該回應狀態為 302、Location 為 /。
   - 題4：`curl -s http://H:P/` 原始碼含 flag。
   - 題5：`curl -s http://H:P/robots.txt` 的 base64 解碼 = 隱藏路徑；`curl -s http://H:P/<解碼路徑>` 含 flag。
3. 每題**只有預期解**，flag 字串與本規格完全一致。
