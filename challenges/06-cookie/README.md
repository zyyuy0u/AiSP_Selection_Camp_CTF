# 餅乾裡的身分

題目主題：網站只相信瀏覽器送回來的 cookie 值，造成 Cookie 竄改與前端信任問題。

完整攻擊路徑：訪問首頁後會得到 `admin=False` cookie，頁面顯示一般使用者。使用開發者工具 Application → Cookies 找到此網站的 `admin` cookie，把值改成 `True` 後重新整理，即可進入管理員頁面並取得 flag。

也可以在瀏覽器 console 執行：

```js
document.cookie = "admin=True"
```

或用 curl 驗證：

```sh
curl -s -b "admin=True" http://<IP>:8106/
```

預期 flag：`AiSP{c00k13_t4mp3r_m4k3s_m3_4dm1n}`
