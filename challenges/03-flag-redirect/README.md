# 眨眼就消失

題目主題：`/flag.php` 的 302 回應 body 含 flag，但瀏覽器跟隨導向後看不到。

完整攻擊路徑：在首頁按下「Get The Flag」，用開發者工具 Network 觀察 `/flag.php` 產生 302 導向 `/`，改用 curl 不加 `-L` 直接請求 `/flag.php`，即可看到 302 回應 body 裡的 flag。

預期 flag：`AiSP{cur1_s33s_wh4t_br0ws3r_h1d3s}`

驗證用 curl：

```sh
curl -i -s http://H:P/flag.php
```
