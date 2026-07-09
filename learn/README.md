# AiSP 資安學習

站內自架的 Flask 學習網站，提供 CTFd 題目可連結的離線教材頁面。內容全繁體中文、深色賽博風、無外部 CDN、字型、圖片或連結。

## 路由

- `/`：首頁與五個主題卡片
- `/sqli`：SQL Injection
- `/command-injection`：OS 命令注入
- `/http-redirect`：HTTP 轉址與 curl
- `/view-source`：檢視原始碼與開發者工具
- `/base64`：Base64 編碼

## 本機執行

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python app.py
```

啟動後開啟 `localhost:5000`。

## Docker

```sh
docker build -t aisp-learn .
docker run --rm -p 8110:5000 aisp-learn
```

容器內使用 `learn` 使用者執行，uid 為 `1000`。

## 離線與連結檢查

```sh
grep -RInE 'https?://|www\\.' .
```

預期沒有輸出；站內導覽只使用 `/sqli` 這類相對路由。
