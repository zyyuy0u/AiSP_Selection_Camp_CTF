# AiSP 甄選營隊 CTF — 部署說明

一鍵部署的 CTF 平台，含繁體中文 CyberRange 風介面、6 個漏洞練習題、提示扣分機制。純內網運行，不需公網。

## 一、快速部署

```bash
# 1) （選用但建議）設定學員存取題目用的伺服器 IP
cp .env.example .env
#   編輯 .env，把 CHALLENGE_HOST 改成這台伺服器的區域網路 IP，例如 192.168.1.50

# 2) 一鍵啟動（會自動 build CTFd + 6 題 + 初始化題目）
docker compose up -d --build
```

啟動後：
- **CTFd 主站**： `http://<伺服器IP>/`（80 埠，經 nginx）或 `http://<伺服器IP>:8000`
- **管理者登入**： 帳號 `admin`，密碼見 `.env`（預設 `AiSPadmin2026!`）
- **6 個題目容器**： `8101`～`8106` 埠（CTFd 題目頁會附上連結）

`seed` 服務會在 CTFd 起來後自動：設定繁體中文、建立 6 題、每題兩個提示（開第一個 −5 分、第二個 −8 分）、附上參考學習連結。此服務執行一次後自動結束，可重複執行不會重複建題。

## 二、計分規則

- 解出一題：**+20 分**（每題固定 20 分）
- 開啟第一個提示：**−5 分**；開啟第二個提示：**−8 分**（開啟前會跳出扣分確認）
- 提示分數即時從總分扣除（可為負），全開兩提示並解出該題淨得 `20 − 5 − 8 = 7` 分

## 三、六個題目

| # | 題目 | 類型 | 埠 | 參考學習資源 |
|---|------|------|----|----|
| 1 | 萬能鑰匙 | SQL Injection 登入繞過 | 8101 | SQL Injection 入門 |
| 2 | 命令接龍 | OS 命令注入（Command Injection） | 8102 | OS Command Injection（PortSwigger） |
| 3 | 眨眼就消失 | 302 轉址 + curl | 8103 | curl 指令教學 |
| 4 | 藏在字裡行間 | 檢視原始碼 / DevTools | 8104 | DevTools 總覽 |
| 5 | 編碼過的祕徑 | robots.txt + Base64 解碼 | 8105 | Base64 編解碼指南 |
| 6 | 餅乾裡的身分 | Cookie 竄改（前端信任） | 8106 | Cookie 與前端信任 |

各題完整攻擊路徑見 `challenges/NN-xxx/README.md`。

## 四、常用維運指令

```bash
docker compose ps                 # 看服務狀態
docker compose logs -f seed       # 看初始化過程
docker compose logs -f ctfd       # 看 CTFd log
docker compose down               # 停止並移除容器（資料保留在 Docker named volume）
docker compose down -v            # 停止並「清空所有資料」，回到全新狀態
```

> 重新初始化題目：`docker compose up -d` 會再跑一次 `seed`（已存在的題目會自動略過）。
> 若要完全重來（清空全部資料）：`docker compose down -v` 後再 `docker compose up -d --build`。
> 資料存放在 Docker named volume（不是資料夾），跨平台穩定。
