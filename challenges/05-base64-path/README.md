# 編碼過的祕徑

題目主題：`robots.txt` 的 `Disallow` 放 base64 編碼過的隱藏路徑，解碼後訪問即可取得 flag。

完整攻擊路徑：先讀取 `/robots.txt`，取得 `Disallow: L3RoM19oMWRkM25fcjAwbV9hMXNw`，將字串做 base64 解碼得到 `/th3_h1dd3n_r00m_a1sp`，訪問該路徑後在金色 flag-box 中看到 flag。

預期 flag：`AiSP{b4s364_d3c0d3d_s3cr3t_p4th}`

解碼驗證：

```sh
echo L3RoM19oMWRkM25fcjAwbV9hMXNw | base64 -d
```

驗證用 curl：

```sh
curl -s http://H:P/robots.txt
curl -s http://H:P/th3_h1dd3n_r00m_a1sp
```
