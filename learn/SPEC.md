# AiSP 資安營隊 — 站內學習網站規格

取代原本連到外部網站的「參考學習資源」。做一個**自架的教學網站**，讓學員在站內就能學到每一題所屬領域的觀念與解題所需知識。純內網、離線可運行、不連任何外部網站。

## 技術與部署
- Python 3.11 + Flask，資料夾 `learn/`，容器內聽 `0.0.0.0:5000`（對外由 compose 映射到 8110）。
- 產出：`app.py`、`requirements.txt`（flask）、`Dockerfile`、`README.md`，模板可用 `templates/` 或 `render_template_string`。
- 全繁體中文。UI 深色賽博風（深藍底、青色 `#1ce7ff` 點綴、等寬標題），**inline CSS、禁用任何外部 CDN / 字型 / 圖片**（離線可跑）。要好讀、responsive、有側邊或頂部導覽可切換 5 個主題。
- 頁面內**不得有連到外部網站的連結**（站內連結可以）。
- Dockerfile 範本（請以非 root 執行，唯讀友善）：
  ```
  FROM python:3.11-slim
  RUN useradd -r -u 1000 -m -d /home/learn learn
  WORKDIR /app
  COPY requirements.txt .
  RUN pip install --no-cache-dir -r requirements.txt
  COPY . .
  USER learn
  EXPOSE 5000
  CMD ["python", "app.py"]
  ```

## 路由（務必完全一致，CTFd 題目會連到這些路徑）
- `/`                首頁：站名「AiSP 資安學習」+ 簡介 + 5 個主題卡片連結。
- `/sqli`            SQL Injection
- `/command-injection`  OS 命令注入（OS Command Injection）
- `/http-redirect`   HTTP 轉址與 curl（302 轉址、瀏覽器自動跟隨、curl 不跟隨）
- `/view-source`     檢視原始碼與開發者工具（View Source / DevTools）
- `/base64`          Base64 編碼

## 每個主題頁的內容結構（都要有實質內容，像一篇入門教學）
1. **這是什麼**：用白話解釋這個概念/漏洞。
2. **原理**：它為什麼會發生 / 背後機制，搭配簡短範例（用 `<pre><code>` 呈現程式碼/指令）。
3. **怎麼識別與利用（通用技巧）**：一般性的方法與範例——例如 SQLi 的 `' OR 1=1 -- `、命令注入的分隔符號 `;`/`&&`/`|`、`curl -i`/不加 `-L`、瀏覽器「檢視原始碼」與 DevTools 的 Elements/Network 分頁、`base64` 解碼指令與線上/離線做法。這些屬於教科書級公開知識，可以寫清楚。
4. **對應到練習**：提示學員這個概念對應到營隊的哪種題型、該從哪裡下手觀察（**不要**直接寫出任何題目的 flag 或某一題的完整答案，保持教學性、非破解答案）。
5. **如何防禦**：對應的安全防禦做法（參數化查詢、輸入驗證/避免 shell=True、正確處理轉址與敏感資料、不要把秘密放前端、編碼≠加密等）——培養正確資安觀念。
6. **關鍵名詞**：3-6 個該領域關鍵字的一句話解釋。

內容深度：每頁至少涵蓋上述 6 段、足以讓一個完全新手看懂並具備解該類題的知識。用語親切、範例具體。

## 驗收（實作時自測）
- `docker build learn` 成功、容器可跑、以非 root（learn/uid 1000）執行。
- `curl -s http://H:P/` 首頁含 5 個主題連結。
- `/sqli /command-injection /http-redirect /view-source /base64` 五頁都回 200 且含實質教學內容（各段落）。
- 全站無任何 `http(s)://<外部網域>` 的連結（可用 grep 檢查：不得出現 feifei/portswigger/techbridge/microsoft/authgear 等外部網域，或任何非本站的 http 連結）。
