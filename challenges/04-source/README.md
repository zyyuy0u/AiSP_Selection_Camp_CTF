# 藏在字裡行間

題目主題：flag 直接藏在首頁 HTML 原始碼中的隱藏元素屬性。

完整攻擊路徑：訪問首頁後畫面看不到 flag，使用開發者工具或檢視原始碼搜尋 DOM，找到 `display:none` 元素的 `data-flag` 屬性即可取得 flag。

預期 flag：`AiSP{v13w_s0urc3_r3v3als_4ll}`

驗證用 curl：

```sh
curl -s http://H:P/
```
