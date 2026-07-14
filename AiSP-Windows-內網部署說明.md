# AiSP 甄選營隊 CTF — Windows 內網部署說明

在一台 Windows 主機上用 Docker 一鍵部署，讓**同一區網**的學員用瀏覽器連進來。純內網、不需公網。

---

## 一、事前準備（Windows 主機）

1. **安裝 Docker Desktop for Windows**
   - 到 Docker 官網下載 Docker Desktop，安裝時選 **WSL 2 backend**（預設）。
   - 安裝後開啟 Docker Desktop，等左下角變綠色（Engine running）。
2. **把整包專案資料夾複製到這台 Windows**（例如放到 `C:\AiSP-CTF\`）。
   - 就是這個含 `docker-compose.yml` 的資料夾。

---

## 二、設定本機 IP（很重要）

學員是連「這台 Windows 的區網 IP」，題目連結也要指到它。

1. 開 **命令提示字元 (CMD)** 或 **PowerShell**，執行：
   ```
   ipconfig
   ```
   找到你所在網路介面卡的 **IPv4 位址**（例如 `192.168.1.50`）。這就是要給學員連的 IP。
2. 在專案資料夾裡，複製 `.env.example` 為 `.env`：
   ```
   copy .env.example .env
   ```
3. 用記事本打開 `.env`，把 `CHALLENGE_HOST` 改成上面的 IPv4：
   ```
   CHALLENGE_HOST=192.168.1.50
   ```
   （其餘 ADMIN 帳密可自行修改；預設 admin / AiSPadmin2026!）

> 建議在路由器把這台主機設成**固定 IP / DHCP 保留**，避免營隊中途 IP 改變。

---

## 三、一鍵啟動

在專案資料夾開 PowerShell / CMD，執行：
```
docker compose up -d --build
```
第一次會下載映像檔並建置，需數分鐘。完成後會自動：建立資料庫、設定繁體中文、建立 6 題與提示、把題目連結指到你的 IP。

檢查狀態：
```
docker compose ps
```
全部 `Up` 即成功。看初始化過程：`docker compose logs seed`。

---

## 四、開放防火牆（讓其他機器連得進來）

Windows 防火牆預設會擋外來連線。用**系統管理員**開啟 PowerShell，貼上：
```powershell
New-NetFirewallRule -DisplayName "AiSP CTF" -Direction Inbound -Action Allow -Protocol TCP -LocalPort 80,8101,8102,8103,8104,8105,8106,8110
```
（或第一次有人連線時 Windows 跳出「允許存取」視窗，勾選**私人網路**並允許。）

---

## 五、存取網址（發給學員）

把 `<IP>` 換成你在第二步查到的 IPv4（例如 192.168.1.50）：

| 用途 | 網址 |
|---|---|
| **CTF 主站（學員入口）** | `http://<IP>/` |
| 管理後台 | `http://<IP>/admin`（admin / 見 .env） |
| 站內學習網站 | `http://<IP>:8110/` |
| 6 個題目 | `http://<IP>:8101` ~ `http://<IP>:8106` |

學員只要開 `http://<IP>/` 註冊帳號即可開始。題目頁的「題目網址」與「參考學習資源」都已自動指到你的 IP。

---

## 六、常用維運指令（在專案資料夾執行）

```
docker compose ps                 # 服務狀態
docker compose logs -f ctfd       # 看 CTFd log
docker compose logs -f seed       # 看初始化
docker compose stop               # 暫停（保留資料）
docker compose start              # 再開
docker compose down               # 停止並移除容器（資料保留在 Docker volume）
docker compose down -v            # 停止並「清空所有資料」，回到全新狀態
```

**重新來過（清空全部資料）**：
```
docker compose down -v
docker compose up -d --build
```

---

## 七、注意事項

- **僅限內網**：這是明文 HTTP，只在營隊區網使用，請勿對公網開放。
- **資料儲存**：資料放在 Docker 管理的 named volume（不是資料夾），跨平台穩定；要備份可用 `docker volume` 相關指令。
- **管理者密碼**：正式使用前請在 `.env` 改掉預設密碼再啟動。
- **IP 變動**：若主機 IP 換了，改 `.env` 的 `CHALLENGE_HOST` 後重跑 `docker compose up -d --build`（會自動更新題目連結）。
