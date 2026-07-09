# AiSP 甄選營隊 CTF

為 AiSP 甄選營隊打造的**一鍵部署 CTF 平台**，以 [CTFd](https://github.com/CTFd/CTFd) 為基礎客製。繁體中文介面、HITCON CyberRange 風格 UI、5 道 Web 入門題、站內學習網站、以及「解題才扣提示分」的計分機制。純內網、離線可運行。

> ⚠️ **安全提醒**：本 repo 內含**所有題目的 flag** 與**管理者預設密碼**。請將此 repo 設為 **private**，並在正式活動前修改 `.env` 內的 `ADMIN_PASSWORD`。

---

## 特色

- 🚀 **一鍵部署**：`docker compose up -d --build`，自動建立資料庫、5 題、提示、繁中設定
- 🌐 **純內網**：不連任何外部網站 / CDN，離線可跑
- 🎨 **客製 UI**：深色賽博風、浮動膠囊導覽列、PixelBlast 動態背景（參考 HITCON Cyber Range x CTF 2025）
- 🇹🇼 **全繁體中文**
- 💡 **提示計分**：開提示**不扣總分**（不會變負）；**解出該題時**才扣（解題淨得 = 題目分數 − 已開提示成本）
- 📚 **站內學習網站**：5 個主題的入門教材（新手向），取代外部連結
- 🔒 **題目容器硬化**：命令注入題以非 root 執行、唯讀檔案系統、丟棄所有 capability

---

## 快速開始

需求：Docker（Desktop）。

```bash
cp .env.example .env
# 編輯 .env，把 CHALLENGE_HOST 改成本機的區網 IP（學員要連的位址），並改掉 ADMIN_PASSWORD

docker compose up -d --build
```

啟動後：

| 用途 | 網址 |
|---|---|
| CTF 主站（學員入口） | `http://<IP>/` |
| 管理後台 | `http://<IP>/admin` |
| 站內學習網站 | `http://<IP>:8110/` |
| 5 個題目 | `http://<IP>:8101` ~ `8105` |

管理者帳號預設 `admin`，密碼見 `.env`。

- **Windows 內網部署**：見 [`AiSP-Windows-內網部署說明.md`](AiSP-Windows-內網部署說明.md)
- **一般部署**：見 [`AiSP-營隊部署說明.md`](AiSP-營隊部署說明.md)

---

## 題目

| # | 題目 | 類型 | 分數 | 埠 |
|---|------|------|------|----|
| 1 | 萬能鑰匙 | SQL Injection 登入繞過 | 20 | 8101 |
| 2 | 命令接龍 | OS 命令注入（Command Injection） | 20 | 8102 |
| 3 | 眨眼就消失 | 302 轉址 + curl | 40 | 8103 |
| 4 | 藏在字裡行間 | 檢視原始碼 / DevTools | 20 | 8104 |
| 5 | 編碼過的祕徑 | robots.txt + Base64 | 20 | 8105 |

每題原始碼在 `challenges/NN-*/`，各含 `README.md` 說明攻擊路徑。

## 計分規則

- 解出一題：**+ 題目分數**（眨眼就消失為 40，其餘每題 20）
- 開第一個提示：該題可得分 **−5**；開第二個提示：**−8**
- 提示只在**解出該題時**才扣（開提示不動總分、永不為負）
- 題目視窗與題目牆卡片會即時顯示「目前可獲得的分數」

---

## 專案結構

```
docker-compose.yml          一鍵編排：CTFd + 5 題容器 + 學習站 + 一次性 seed
CTFd/                        CTFd 本體（客製主題、計分、繁中）
  themes/core/               客製 UI（aisp.css、PixelBlast 背景、繁中模板）
challenges/                  5 個漏洞題目 web app（各自 Dockerfile）
learn/                       站內學習網站（Flask，5 主題教材）
seed/                        一次性初始化（建題 / flag / 提示 / 繁中設定）
.env.example                 部署設定範例
```

## 設定（`.env`）

| 變數 | 說明 | 預設 |
|---|---|---|
| `CHALLENGE_HOST` | 學員存取題目/學習站的主機位址（設為伺服器區網 IP） | `127.0.0.1` |
| `ADMIN_NAME` / `ADMIN_PASSWORD` / `ADMIN_EMAIL` | 管理者帳號 | `admin` / `AiSPadmin2026!` / … |

## 維運

```bash
docker compose ps                 # 服務狀態
docker compose logs -f seed       # 初始化過程
docker compose down               # 停止（資料保留在 Docker named volume）
docker compose down -v            # 停止並清空所有資料
```

資料存放於 Docker **named volume**（跨 Mac/Windows/Linux 可攜）。

---

## 授權與致謝

- 基於 [CTFd](https://github.com/CTFd/CTFd)（Apache-2.0），詳見 [`LICENSE`](LICENSE)
- UI 靈感來自 HITCON Cyber Range x CTF 2025
- 客製與題目：AiSP 甄選營隊
