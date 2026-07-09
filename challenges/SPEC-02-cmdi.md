# 題目 2（改版）— OS Command Injection　資料夾 `challenges/02-cmdi/`

取代舊的 02-robots。給資安入門營隊，難度要**簡單直白**：`; ls ;` 這種等級就能 RCE。

## 主題
- 顯示名稱：命令接龍
- 情境：一個「網路連線診斷工具」，讓使用者輸入主機位址後，後端用 ping 測試連線並把結果顯示出來。
- 漏洞：後端用 `subprocess` 以 **`shell=True`** 把使用者輸入直接拼進命令字串執行，完全沒過濾 → OS Command Injection。

## 實作要求（Python 3.11 + Flask，容器內聽 0.0.0.0:5000）
- `/` 首頁：一個表單，欄位「主機位址」+ 送出按鈕（POST 到 `/` 或 `/ping`）。UI 全繁中、inline style、禁外部 CDN，風格乾淨（可用終端機/深色感）。
- 後端：`cmd = "ping -c 1 " + user_input`，用 `subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=5)`，把 stdout+stderr 顯示在頁面（用 `<pre>` 呈現）。**務必是字串拼接 + shell=True 的真漏洞**，不要用參數陣列。
- flag：放在容器內一個檔案 `flag.txt`（與 app.py 同目錄，內容就是 flag 字串），這樣學員注入 `; ls ;` 看得到 `flag.txt`，再注入讀檔命令即可取得。
  - Flag 內容：`AiSP{c0mm4nd_1nj3ct10n_rc3_pwn3d}`
- Dockerfile：以 python:3.11-slim 為底，**需安裝 ping**（`apt-get update && apt-get install -y --no-install-recommends iputils-ping && rm -rf /var/lib/apt/lists/*`），再照常 COPY、pip install flask、EXPOSE 5000、CMD python app.py。確保容器內 `ping` 指令存在。
- README.md：主題、完整攻擊路徑、flag、curl 驗證指令。

## 正解路徑（實作時請自測概念）
- 在「主機位址」輸入類似 `127.0.0.1 ; ls` → 頁面除了 ping 結果，還會多出目錄列表，看到 `flag.txt`。
- 再輸入 `127.0.0.1 ; cat flag.txt` → 頁面顯示 flag。

## 驗收條件（Opus 會實測）
1. `docker build challenges/02-cmdi` 成功、容器跑得起來、`ping` 存在。
2. 正常輸入（如 `127.0.0.1`）→ 顯示 ping 結果、**不**顯示 flag。
3. 注入 `127.0.0.1 ; cat flag.txt`（或 `; ls` 後接讀檔）→ 回應含 `AiSP{c0mm4nd_1nj3ct10n_rc3_pwn3d}`（逐字相符）。
4. 只有預期解，flag 檔內容與規格一致。
