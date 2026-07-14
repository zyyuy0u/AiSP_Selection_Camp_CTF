from flask import Flask, render_template_string

app = Flask(__name__)


TOPICS = [
    {
        "slug": "sqli",
        "path": "/sqli",
        "title": "SQL Injection",
        "tagline": "從登入框和搜尋框開始，看懂一段輸入怎麼意外改變資料查詢。",
    },
    {
        "slug": "command-injection",
        "path": "/command-injection",
        "title": "OS 命令注入",
        "tagline": "用 ping 小工具當例子，理解為什麼多打一個分號可能變成新命令。",
    },
    {
        "slug": "http-redirect",
        "path": "/http-redirect",
        "title": "HTTP 轉址與 curl",
        "tagline": "看懂網頁跳轉前後發生什麼，學會用 curl 停在第一個回應。",
    },
    {
        "slug": "view-source",
        "path": "/view-source",
        "title": "檢視原始碼與開發者工具",
        "tagline": "打開瀏覽器內建工具，從網頁原始文字、請求和回應中找線索。",
    },
    {
        "slug": "base64",
        "path": "/base64",
        "title": "Base64 編碼",
        "tagline": "認出像亂碼的英數字串，並用紙筆把 SGk= 算回 Hi。",
    },
    {
        "slug": "cookie",
        "path": "/cookie",
        "title": "Cookie 與前端信任",
        "tagline": "看懂瀏覽器怎麼保管、送出 cookie，以及為什麼伺服器不能盲目相信它。",
    },
]


PAGES = {
    "sqli": {
        "title": "SQL Injection",
        "subtitle": "這頁在講登入框、搜尋框背後的資料查詢。資料庫就是存放資料的電子表格；SQL 是用來跟資料庫說「請幫我找資料」的語言。",
        "sections": [
            {
                "title": "這是什麼",
                "body": """
                <p>SQL Injection，常縮寫為 SQLi，意思是「把多餘的 SQL 片段塞進輸入欄位」。想像一個登入頁有帳號和密碼兩格。你輸入 <code>alice</code> 和 <code>1234</code> 後，網站後面可能會問資料庫：「有沒有帳號是 alice、密碼是 1234 的人？」</p>
                <p>問題出在有些程式會直接把你打的字貼進查詢句子。這時你打的不只是一個名字，還可能讓整句查詢變成別的意思。CTF 是 Capture The Flag 的縮寫，是用小題目練習觀察與推理的活動；在入門題裡，SQLi 常出現在登入框、搜尋框、網址列的 <code>?id=1</code>，或 API 參數。API 是程式跟程式交換資料的入口。</p>
                """,
            },
            {
                "title": "原理",
                "body": """
                <p>漏洞核心是「程式指令」和「使用者輸入」沒有分清楚。下面這段程式把帳號和密碼直接黏進 SQL 字串。字串就是一段文字；單引號 <code>'</code> 常用來表示文字的開始和結束。</p>
                <pre><code>username = request.form["username"]
password = request.form["password"]
sql = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"</code></pre>
                <p>如果帳號欄打 <code>admin' -- </code>，單引號可能提早結束帳號文字，<code>--</code> 在很多 SQL 裡表示「後面是註解，不用執行」。資料庫不會猜這是不是你亂打的，它只會照收到的完整 SQL 去做。</p>
                """,
            },
            {
                "title": "怎麼識別與利用（通用技巧）",
                "body": """
                <p>先找「會查資料」的位置：登入頁、搜尋欄、商品編號、文章 id、排序或篩選。你可以先輸入正常值，看頁面會顯示什麼；再輸入一個單引號 <code>'</code>，觀察有沒有錯誤訊息、空白結果、登入狀態改變，或頁面文字變多變少。</p>
                <pre><code>' OR 1=1 -- 
' OR 'a'='a
' AND 1=2 -- 
admin' -- </code></pre>
                <p>這些例子通常打在登入框、搜尋框或網址參數值的位置。<code>1=1</code> 永遠是真的，<code>1=2</code> 永遠是假的；比較兩次結果，可以知道你的輸入有沒有影響查詢。Payload 是你為了測試而送出的特殊輸入，不是魔法咒語；每次都要知道它想測什麼。</p>
                """,
            },
            {
                "title": "對應到練習",
                "body": """
                <p>看到題目有登入頁時，可以先用任意帳密登入，記下失敗訊息。接著在帳號欄試 <code>'</code>，如果出現 SQL 錯誤或頁面變得不同，代表這個欄位可能進到資料庫查詢。看到 <code>?id=1</code> 時，可以把 1 改成 2、3，確認頁面是不是在查不同資料。</p>
                <p>練習時不要急著找最終答案。先寫下你的猜測，例如「帳號欄會被貼進 SQL」、「密碼檢查在 SQL 的後半段」。再用很小的輸入變化驗證它。這樣就算第一次失敗，也知道下一步該改哪裡。</p>
                """,
            },
            {
                "title": "如何防禦",
                "body": """
                <p>最重要的防禦是參數化查詢，也叫 prepared statement。它的意思是先把 SQL 句子的骨架固定好，再把使用者輸入當成「值」放進去，避免輸入變成新的 SQL 指令。</p>
                <pre><code>cursor.execute(
    "SELECT * FROM users WHERE username = ? AND password = ?",
    (username, password),
)</code></pre>
                <p>另外，資料庫帳號只給必要權限，例如查會員資料的帳號不該能刪整張表。錯誤訊息也不要把完整 SQL 顯示給使用者。防禦 SQLi 的核心很簡單：使用者輸入永遠只能是資料，不能變成指令。</p>
                """,
            },
            {
                "title": "關鍵名詞",
                "body": """
                <dl>
                    <dt>資料庫</dt><dd>存放資料的電子表格，可以查帳號、文章、商品和分數。</dd>
                    <dt>SQL</dt><dd>跟資料庫溝通的查詢語言，例如請它找出某個使用者。</dd>
                    <dt>註解</dt><dd>在程式或 SQL 裡給人看的備註；在 SQLi 中可能讓後半段檢查被忽略。</dd>
                    <dt>布林條件</dt><dd>結果只有真或假的判斷，例如 <code>1=1</code> 是真，<code>1=2</code> 是假。</dd>
                    <dt>最小權限</dt><dd>帳號只拿完成工作需要的權限，出事時影響比較小。</dd>
                </dl>
                """,
            },
        ],
    },
    "command-injection": {
        "title": "OS 命令注入",
        "subtitle": "這頁在講網站把你的輸入拿去交給電腦執行時會發生什麼。OS 是作業系統，例如 Linux 或 macOS；shell 或命令列是用打字指揮電腦做事的地方。",
        "sections": [
            {
                "title": "這是什麼",
                "body": """
                <p>OS 命令注入是指網站原本只想把你的輸入當成一個參數，結果卻讓你追加新的系統命令。常見畫面像是「輸入 IP，幫你 ping 一下」、「輸入檔名，幫你轉檔」、「輸入網址，幫你檢查連線」。</p>
                <p>例如你在欄位打 <code>127.0.0.1</code>，後端可能執行 <code>ping -c 1 127.0.0.1</code>。如果程式沒有處理好，你打 <code>127.0.0.1; whoami</code>，分號後面的 <code>whoami</code> 可能被當成第二個命令執行，頁面就可能顯示伺服器目前用哪個帳號在跑。</p>
                """,
            },
            {
                "title": "原理",
                "body": """
                <p>shell 會看懂一些有特殊意思的符號。分號 <code>;</code> 表示「前一個命令跑完，再跑下一個」；管線 <code>|</code> 表示「把前一個命令的輸出交給下一個」。如果程式把整段命令用文字黏起來，就很容易讓輸入跨出原本的位置。</p>
                <pre><code>target = request.args.get("host", "")
cmd = "ping -c 1 " + target
output = subprocess.check_output(cmd, shell=True, text=True)</code></pre>
                <p>上面這段中，<code>shell=True</code> 代表「請 shell 幫我解析這整段文字」。開發者以為使用者只會填 IP，但 shell 看到的是完整命令列，所以特殊符號也會被解讀。</p>
                """,
            },
            {
                "title": "怎麼識別與利用（通用技巧）",
                "body": """
                <p>先找看起來會呼叫系統工具的功能，例如 ping、查 DNS、產生壓縮檔、讀取檔名、轉圖片格式。DNS 是把網域名稱換成 IP 位址的通訊錄。先輸入正常值，看看輸出是不是像命令列文字，例如有封包數量、檔案列表或錯誤訊息。</p>
                <pre><code>127.0.0.1; whoami
127.0.0.1 && id
127.0.0.1 | wc -c
$(whoami)
`whoami`</code></pre>
                <p>這些內容通常打在「IP」、「主機」、「檔名」之類的輸入欄。<code>whoami</code> 會顯示目前使用者，<code>id</code> 會顯示使用者編號和群組，<code>wc -c</code> 會計算前面輸出的字元數。如果畫面沒有直接顯示結果，可以觀察錯誤訊息、等待時間變長，或回應長度變化。</p>
                """,
            },
            {
                "title": "對應到練習",
                "body": """
                <p>遇到「請輸入 IP」的題目，可以先打 <code>127.0.0.1</code> 看正常輸出。再試 <code>127.0.0.1; whoami</code>，如果頁面多出使用者名稱，就代表分號後面的命令有被執行。接著可以試 <code>pwd</code> 看目前目錄，或 <code>ls</code> 看同一層有哪些檔案。</p>
                <p>練習時請從不破壞環境的命令開始。不要一開始就猜某個檔案路徑，也不要執行會刪檔或大量消耗資源的命令。先確認「特殊符號能不能過」、「命令結果看不看得到」、「程式在哪個目錄」。</p>
                """,
            },
            {
                "title": "如何防禦",
                "body": """
                <p>最好的做法是不要讓 shell 解析使用者輸入。若真的需要呼叫外部程式，請把命令和參數分成清楚的清單，讓使用者輸入只是一個參數，不是一整段可被解析的命令文字。</p>
                <pre><code>subprocess.run(
    ["ping", "-c", "1", target],
    check=True,
    capture_output=True,
    text=True,
)</code></pre>
                <p>也要檢查輸入格式。IP 欄位就只接受真的 IP，檔名欄位就限制在指定資料夾和副檔名內。程式執行時只給必要權限，並設定逾時和輸出大小上限，避免一個輸入讓伺服器做太多事。</p>
                """,
            },
            {
                "title": "關鍵名詞",
                "body": """
                <dl>
                    <dt>shell</dt><dd>用打字下命令給電腦的地方，例如終端機裡輸入 <code>ls</code> 列檔案。</dd>
                    <dt>命令分隔符</dt><dd>連接多個命令的符號，例如分號和 <code>&amp;&amp;</code>。</dd>
                    <dt>管線</dt><dd><code>|</code>，把前一個命令的輸出交給下一個命令處理。</dd>
                    <dt>白名單驗證</dt><dd>只允許明確合法的格式，例如 IP 欄只收 IP，不收其他文字。</dd>
                    <dt>逾時</dt><dd>命令跑太久就停止，避免伺服器一直等。</dd>
                </dl>
                """,
            },
        ],
    },
    "http-redirect": {
        "title": "HTTP 轉址與 curl",
        "subtitle": "這頁在講你點開網址後，伺服器可能先叫瀏覽器跳去另一頁。HTTP 是瀏覽器和網站伺服器交換訊息的規則；curl 是在命令列用打字發 HTTP 請求的小工具。",
        "sections": [
            {
                "title": "這是什麼",
                "body": """
                <p>HTTP 轉址就是伺服器回覆：「你要的東西不在這裡，請去另一個位置。」瀏覽器是開網頁的程式，例如 Chrome、Firefox 或 Safari。瀏覽器通常會自動跟著跳，所以你常常只看到最後一頁，看不到中間發生過什麼。</p>
                <p>狀態碼是 HTTP 回應裡的三位數結果，例如 <code>200</code> 表示成功，<code>302</code> 常表示暫時轉址。標頭是 HTTP 訊息上方的欄位，像包裹上的地址標籤；轉址時常見的標頭是 <code>Location</code>，它告訴瀏覽器下一站去哪裡。</p>
                """,
            },
            {
                "title": "原理",
                "body": """
                <p>伺服器回傳 <code>302</code> 時，意思是「先不要停在這裡，請去 <code>Location</code> 指定的位置」。瀏覽器預設會自動跟過去；curl 預設會停在第一個回應，這讓我們可以看見瀏覽器快速略過的內容。</p>
                <pre><code>HTTP/1.1 302 Found
Location: /next-step
X-Training-Hint: read-the-first-response

請改到下一頁</code></pre>
                <p>上面例子中，<code>X-Training-Hint</code> 是一個自訂標頭。你如果只看瀏覽器畫面，可能直接到 <code>/next-step</code>，錯過第一個回應裡的提示。解題時要把「最後看到的網頁」拆成「每一次請求和每一次回應」。</p>
                """,
            },
            {
                "title": "怎麼識別與利用（通用技巧）",
                "body": """
                <p>打開命令列，輸入 <code>curl -i</code> 加上網址，可以看到狀態碼、標頭和內容。不加 <code>-L</code> 時，curl 會停在第一個轉址回應；加上 <code>-L</code> 才會像瀏覽器一樣一路跟到最後。</p>
                <pre><code>curl -i localhost:5000/some-path
curl -i -L localhost:5000/some-path
curl -I localhost:5000/some-path</code></pre>
                <p>第一行會停在第一個回應，你會看到 <code>HTTP/1.1 302</code> 和 <code>Location</code>。第二行會跟著跳轉，可以比較最後頁面差在哪裡。第三行的 <code>-I</code> 只看標頭，適合快速確認有沒有轉址。</p>
                """,
            },
            {
                "title": "對應到練習",
                "body": """
                <p>如果題目一點開就跳到另一頁，或網址列一閃而過，可以先複製原本網址，改用 <code>curl -i</code> 查看。請特別看第一行狀態碼、<code>Location</code>、任何看起來不像標準欄位的自訂標頭，以及轉址前短短的文字內容。</p>
                <p>不要急著把 <code>-L</code> 加上去。先停在第一個回應，確認它想把你帶去哪裡，再決定要不要跟著走。很多入門題的重點，就是讓你發現瀏覽器自動幫你跳過了某段資訊。</p>
                """,
            },
            {
                "title": "如何防禦",
                "body": """
                <p>轉址前的回應也可能被工具、伺服器日誌或瀏覽器記錄，所以不要把密碼、登入 token、內部路徑或除錯提示放在 <code>Location</code>、自訂標頭或短暫 HTML 裡。HTML 是網頁的原始文字檔，瀏覽器會把它排版成你看到的畫面。</p>
                <p>如果網站讓使用者指定跳轉目的地，例如登入後回到某個頁面，請只允許站內路徑或固定代號。不要讓使用者填任意網域，否則壞人可以把可信網站變成跳往假登入頁的入口。</p>
                """,
            },
            {
                "title": "關鍵名詞",
                "body": """
                <dl>
                    <dt>HTTP</dt><dd>瀏覽器和網站伺服器交換請求、回應的規則。</dd>
                    <dt>狀態碼</dt><dd>HTTP 回應的三位數結果，例如 200 成功、302 轉址。</dd>
                    <dt>Location</dt><dd>轉址回應裡指定下一個位置的標頭。</dd>
                    <dt>curl -i</dt><dd>顯示狀態碼、標頭和內容，適合看原始回應。</dd>
                    <dt>curl -L</dt><dd>要求 curl 跟隨轉址，會看到最後頁面。</dd>
                </dl>
                """,
            },
        ],
    },
    "view-source": {
        "title": "檢視原始碼與開發者工具",
        "subtitle": "這頁在講如何看瀏覽器已經拿到的資料。HTML 是網頁的原始文字檔；DevTools 是瀏覽器內建的開發者工具，可以看網頁結構、請求和回應。",
        "sections": [
            {
                "title": "這是什麼",
                "body": """
                <p>檢視原始碼就是看伺服器送來的 HTML 原文。開發者工具，常叫 DevTools，是瀏覽器內建的檢查面板；你可以按右鍵選「檢查」，或按 F12 打開。它能看到目前頁面結構、樣式、JavaScript、cookie 和每一次網路請求。</p>
                <p>JavaScript 是讓網頁能互動的程式語言，CSS 是控制顏色和排版的樣式文字。CTF 入門題可能把提示放在 HTML 註解、隱藏欄位、JavaScript 變數、CSS 類別名稱，或 Network 分頁的回應裡。Network 是 DevTools 裡記錄網頁載入了哪些檔案和資料的分頁。</p>
                """,
            },
            {
                "title": "原理",
                "body": """
                <p>瀏覽器先收到 HTML，再把它整理成 DOM。DOM 是瀏覽器心中那棵「網頁元素樹」，JavaScript 可以修改它，所以你看到的畫面可能和最初原始碼不完全一樣。Elements 是 DevTools 裡查看目前 DOM 和 CSS 的分頁。</p>
                <pre><code>&lt;!-- training hint: comments are visible in source --&gt;
&lt;input type="hidden" name="level" value="beginner"&gt;
&lt;script&gt;
  const mode = "client-side-visible";
&lt;/script&gt;</code></pre>
                <p>上面第一行是 HTML 註解，畫面不會顯示，但檢視原始碼會看得到。第二行是隱藏欄位，表單送出時仍會一起送出。只要資料已經送到前端，使用者就有機會看到；「隱藏」不等於「保密」。</p>
                """,
            },
            {
                "title": "怎麼識別與利用（通用技巧）",
                "body": """
                <p>先在頁面按右鍵選「檢視網頁原始碼」，找 <code>&lt;!-- --&gt;</code> 這種註解、<code>hidden</code> 欄位、看起來可疑的文字和載入的本地腳本。再打開 DevTools：Elements 看目前頁面元素，Network 看每個請求的網址、狀態碼、標頭和回應內容。</p>
                <pre><code>觀察順序建議：
1. View Source：找註解、hidden input、script 路徑
2. Elements：看 DOM 是否被 JavaScript 改動
3. Network：重新整理後檢查每個請求與回應
4. Storage：查看 cookie、localStorage、sessionStorage</code></pre>
                <p>Storage 是 DevTools 裡查看瀏覽器儲存資料的地方，cookie 是網站存在瀏覽器的小段資料。若畫面上看不到內容，不代表回應裡沒有；Network 分頁可以直接點開 API 回應，Elements 也可以暫時取消 CSS 隱藏效果。</p>
                """,
            },
            {
                "title": "對應到練習",
                "body": """
                <p>看到題目提示「source」、「front-end」、「hidden」、「developer」，或頁面幾乎空白時，先檢視原始碼。接著重新整理頁面並看 Network，確認有沒有載入額外的本地 JavaScript 檔、JSON 回應或圖片。JSON 是常見的資料格式，看起來像 <code>{"name":"alice"}</code>。</p>
                <p>找到線索後，先判斷它是方向還是答案。例如前端可能只告訴你下一個路徑、參數名稱或按鈕邏輯。真正的登入、權限和答案驗證應該在後端完成，不要把前端顯示當成一定可信。</p>
                """,
            },
            {
                "title": "如何防禦",
                "body": """
                <p>不要把秘密放在前端，包括 flag、API key、管理者 token、未公開路徑或除錯註解。API key 是程式呼叫服務時使用的識別碼；token 是常用來代表登入狀態或權限的一段文字。只要送到瀏覽器，就可能被使用者看到。</p>
                <p>重要驗證必須在後端執行。前端可以提醒使用者欄位格式錯了，但伺服器仍要重新檢查身分、權限和資料內容。部署前也要移除測試註解、source map 和不必要的除錯輸出。source map 是讓開發者把壓縮後程式對回原始碼的輔助檔。</p>
                """,
            },
            {
                "title": "關鍵名詞",
                "body": """
                <dl>
                    <dt>HTML</dt><dd>網頁的原始文字檔，瀏覽器會把它變成畫面。</dd>
                    <dt>DevTools</dt><dd>瀏覽器內建的開發者工具，可以看元素、請求、儲存資料和錯誤。</dd>
                    <dt>DOM</dt><dd>瀏覽器整理出的網頁元素樹，JavaScript 可以修改它。</dd>
                    <dt>Network</dt><dd>記錄網頁載入每個檔案和 API 回應的分頁。</dd>
                    <dt>Hidden Input</dt><dd>畫面上不顯示、但表單送出時仍會送出的欄位。</dd>
                </dl>
                """,
            },
        ],
    },
    "base64": {
        "title": "Base64 編碼",
        "subtitle": "Base64 是把資料改寫成一般文字的編碼方式，不是加密。這頁只做兩件事：認出它，並用紙筆把一小段 Base64 還原成原本文字。",
        "sections": [
            {
                "title": "什麼是 Base64",
                "body": """
                <p>Base64 是一種編碼方式。編碼就是把資料換一種寫法，方便放進某些地方；它不是加密，因為不需要密碼或金鑰就可以還原。Base64 會把資料變成只使用 <code>A-Z</code>、<code>a-z</code>、<code>0-9</code>、<code>+</code>、<code>/</code> 這 64 種字元的文字，最後有時會出現 <code>=</code> 當補位。</p>
                <p>為什麼要這樣做？有些地方只適合放一般文字，例如網址參數、表單欄位、設定檔或一段純文字訊息。圖片、檔案或特殊符號直接放進去可能壞掉；先轉成 Base64，就比較容易安全地塞進這些只收文字的地方。</p>
                <p>怎麼一眼認出它？它常看起來像一串英文字母和數字混在一起的亂碼，例如 <code>SGk=</code>、<code>aGVsbG8=</code>。長度常接近 4 的倍數，結尾常有一個或兩個 <code>=</code>。看到這種字串時，可以先懷疑它是 Base64，但還是要解碼確認。</p>
                """,
            },
            {
                "title": "手算解碼教學",
                "body": """
                <p>Base64 的每個字元代表一個 0 到 63 的數字。對照規則是：<code>A=0</code>、<code>B=1</code>，一路到 <code>Z=25</code>；<code>a=26</code> 到 <code>z=51</code>；<code>0=52</code> 到 <code>9=61</code>；<code>+=62</code>；<code>/=63</code>。<code>=</code> 只是補位，手算時不當成資料。</p>
                <p>位元 bit 是電腦裡最小的 0 或 1；位元組 byte 是 8 個位元，常用來表示一個英文字元。ASCII 是一張常用英文文字對照表，例如十進位 72 對應 <code>H</code>，105 對應 <code>i</code>。</p>
                <pre><code>手算步驟：
1. 每個 Base64 字元查出它的數字，遇到 = 先記得它是補位。
2. 把每個數字寫成 6 位元二進位，不足 6 位就在前面補 0。
3. 把所有 6 位元接成一長串。
4. 從左到右每 8 位元切一組，也就是一個位元組。
5. 每組 8 位元換成十進位，再對照 ASCII 表變回字元。</code></pre>
                <p>完整範例：把 <code>SGk=</code> 算回原本文字。</p>
                <pre><code>1. 查 Base64 表：
   S = 18
   G = 6
   k = 36
   = 是補位，不算資料

2. 轉成 6 位元二進位：
   18 = 010010
    6 = 000110
   36 = 100100

3. 接成一長串：
   010010 000110 100100
   → 010010000110100100

4. 每 8 位元切一組：
   01001000 01101001 00
   最後的 00 是因為 = 補位留下的零，丟掉。

5. 對照 ASCII：
   01001000 = 十進位 72  = H
   01101001 = 十進位 105 = i

所以 SGk= 解碼後是 Hi。</code></pre>
                <p>常用 ASCII 小表：<code>A=65</code>、<code>B=66</code>、<code>H=72</code>、<code>a=97</code>、<code>i=105</code>、<code>0=48</code>、空白字元 <code>space=32</code>。做題時不需要背完整表，範例只要能看懂查表流程即可。</p>
                """,
            },
        ],
    },
    "cookie": {
        "title": "Cookie 與前端信任",
        "subtitle": "這頁在講網站怎麼請瀏覽器幫忙保管一小段資料，以及為什麼伺服器不能只看那段資料就決定你是誰。",
        "sections": [
            {
                "title": "什麼是 Cookie",
                "body": """
                <p>Cookie 是瀏覽器幫網站保管的一小段文字。你可以把它想成遊樂園發給你的手環：你每次走到同一個入口，工作人員看到手環，就知道你剛剛來過、可能是誰、或有哪些設定。</p>
                <p>在網站裡，伺服器可以回覆瀏覽器：「請幫我記住這段資料。」之後你再次連到同一個網站時，瀏覽器會自動把符合條件的 cookie 一起送回去。使用者通常不會注意到這件事，但它每次請求都可能發生。</p>
                <pre><code>Set-Cookie: theme=dark
Cookie: theme=dark</code></pre>
                <p>第一行像是網站請瀏覽器存資料，第二行像是瀏覽器下次把資料帶回網站。cookie 可以拿來記住偏好的語言、購物車代號、登入狀態代號，或其他短文字。</p>
                """,
            },
            {
                "title": "為什麼這會有風險",
                "body": """
                <p>cookie 存在你的電腦和瀏覽器裡，所以你可以看見它，也可能修改它。這本身不是問題，因為真正重要的判斷應該由伺服器完成。</p>
                <p>風險出現在伺服器太相信前端送回來的原始值。例如 cookie 裡只寫著某個身分開關，伺服器看到它就直接相信你是那個身分，沒有再查資料庫、沒有檢查簽章、也沒有確認這是不是伺服器自己核發的結果。這時使用者只要改掉 cookie 內容，就可能讓伺服器做出錯誤判斷。</p>
                <p>重點不是「cookie 不安全」，而是「不能把使用者能改的文字當成權限證明」。前端可以幫忙記資料，但權限和身分一定要由後端驗證。</p>
                """,
            },
            {
                "title": "怎麼查看與修改 cookie",
                "body": """
                <p>用瀏覽器開啟題目網站後，按 <code>F12</code> 打開開發者工具。不同瀏覽器的名稱略有差異，但大致可以從 Application（應用程式）或 Storage（儲存）分頁找到 Cookies。點進目前網站的網域，就能看到 cookie 名稱和值。</p>
                <pre><code>操作順序：
1. 開啟題目頁面
2. 按 F12 打開開發者工具
3. 找 Application / Storage
4. 點 Cookies，再點目前網站
5. 查看每一筆 cookie 的 Name 和 Value</code></pre>
                <p>你也可以在 Console（主控台）輸入 <code>document.cookie</code>，瀏覽器會顯示目前頁面能讀到的 cookie 文字。若要練習修改，通常可以在 cookie 表格裡雙擊 Value 欄位，或在 console 設定新的 cookie 文字。</p>
                <p>改完 cookie 後，重新整理頁面。因為瀏覽器每次連線都會自動附上 cookie，所以伺服器收到的資料也會跟著變。</p>
                """,
            },
            {
                "title": "正確做法（防禦）",
                "body": """
                <p>伺服器端要自己驗證身分，不能只相信前端送來的原始值。常見做法是 session：cookie 裡只放一個隨機且難猜的 session id，真正的使用者身分和權限存在伺服器端。伺服器收到 session id 後，再查自己的資料確認這個人是誰。</p>
                <p>另一種做法是簽章。簽章可以讓伺服器檢查資料是不是自己發出的、途中有沒有被改過。使用者即使看得到內容，也不能偽造有效簽章。</p>
                <p>防禦原則很直接：cookie 可以當成「帶回來的收據號碼」，但不能把使用者能修改的收據內容直接當成真實權限。每次涉及登入、管理員、付款、成績或私人資料，都要在後端重新確認。</p>
                """,
            },
            {
                "title": "關鍵名詞",
                "body": """
                <dl>
                    <dt>Cookie</dt><dd>瀏覽器替網站保存的小段文字，每次連到同一網站時可能會自動送回去。</dd>
                    <dt>前端</dt><dd>使用者瀏覽器裡看到與能操作的部分，例如 HTML、CSS、JavaScript 和瀏覽器儲存資料。</dd>
                    <dt>後端</dt><dd>網站伺服器端的程式，負責真正查資料、驗證身分和決定權限。</dd>
                    <dt>Session</dt><dd>伺服器記住登入狀態的方式，通常讓 cookie 只保存一個查詢用的隨機代號。</dd>
                    <dt>簽章</dt><dd>用來檢查資料是否由伺服器核發、是否被改過的保護機制。</dd>
                </dl>
                """,
            },
        ],
    },
}


BASE_TEMPLATE = """
<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{{ page_title }}｜AiSP 新手學習</title>
  <style>
    :root {
      --bg: #07111f;
      --panel: #0c1c2e;
      --panel-2: #102840;
      --text: #e8f7ff;
      --muted: #9fc0ce;
      --cyan: #1ce7ff;
      --green: #62ffb6;
      --line: rgba(28, 231, 255, 0.24);
      --warn: #ffd166;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      color: var(--text);
      background:
        radial-gradient(circle at 18% 8%, rgba(28, 231, 255, 0.12), transparent 28rem),
        linear-gradient(180deg, #06101c 0%, var(--bg) 52%, #040a12 100%);
      font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      line-height: 1.75;
    }
    body::before {
      content: "";
      position: fixed;
      inset: 0;
      pointer-events: none;
      background-image:
        linear-gradient(rgba(28, 231, 255, 0.06) 1px, transparent 1px),
        linear-gradient(90deg, rgba(28, 231, 255, 0.05) 1px, transparent 1px);
      background-size: 40px 40px;
      mask-image: linear-gradient(to bottom, rgba(0,0,0,0.8), transparent 75%);
    }
    a { color: inherit; }
    .shell {
      width: min(1120px, calc(100% - 32px));
      margin: 0 auto;
      position: relative;
    }
    header {
      border-bottom: 1px solid var(--line);
      background: rgba(7, 17, 31, 0.88);
      position: sticky;
      top: 0;
      z-index: 10;
      backdrop-filter: blur(14px);
    }
    .nav {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 18px;
      min-height: 72px;
    }
    .brand {
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-weight: 800;
      letter-spacing: 0;
      color: var(--cyan);
      text-decoration: none;
      white-space: nowrap;
      text-shadow: 0 0 18px rgba(28, 231, 255, 0.35);
    }
    .links {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      justify-content: flex-end;
    }
    .links a {
      border: 1px solid rgba(28, 231, 255, 0.18);
      color: var(--muted);
      padding: 7px 10px;
      border-radius: 8px;
      text-decoration: none;
      font-size: 0.92rem;
      background: rgba(12, 28, 46, 0.72);
    }
    .links a:hover, .links a.active {
      color: var(--text);
      border-color: var(--cyan);
      box-shadow: 0 0 0 1px rgba(28, 231, 255, 0.16), 0 0 18px rgba(28, 231, 255, 0.12);
    }
    main { padding: 48px 0 70px; }
    .hero {
      padding: 34px 0 26px;
      border-bottom: 1px solid var(--line);
      margin-bottom: 26px;
    }
    .kicker {
      color: var(--green);
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.9rem;
      margin: 0 0 10px;
    }
    h1, h2, h3 {
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      letter-spacing: 0;
      line-height: 1.25;
    }
    h1 {
      font-size: clamp(2.2rem, 6vw, 4.8rem);
      margin: 0 0 14px;
      color: #f5fdff;
      text-shadow: 0 0 26px rgba(28, 231, 255, 0.22);
    }
    .lead {
      color: var(--muted);
      max-width: 820px;
      font-size: 1.1rem;
      margin: 0;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
      margin: 28px 0;
    }
    .card, .section {
      background: linear-gradient(180deg, rgba(16, 40, 64, 0.9), rgba(12, 28, 46, 0.94));
      border: 1px solid rgba(28, 231, 255, 0.18);
      border-radius: 8px;
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.28);
    }
    .card {
      min-height: 190px;
      padding: 18px;
      text-decoration: none;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }
    .card:hover {
      border-color: var(--cyan);
      transform: translateY(-2px);
      transition: 160ms ease;
    }
    .card h2 {
      margin: 0 0 10px;
      color: var(--cyan);
      font-size: 1.08rem;
    }
    .card p {
      color: var(--muted);
      margin: 0;
      font-size: 0.95rem;
    }
    .card span {
      color: var(--green);
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      margin-top: 18px;
      font-size: 0.9rem;
    }
    .sections {
      display: grid;
      gap: 18px;
    }
    .section {
      padding: 24px;
      overflow: hidden;
    }
    .section h2 {
      display: flex;
      gap: 12px;
      align-items: baseline;
      margin: 0 0 12px;
      color: var(--cyan);
      font-size: 1.28rem;
    }
    .num {
      color: var(--green);
      font-size: 0.95rem;
    }
    p { margin: 0 0 12px; }
    p:last-child { margin-bottom: 0; }
    code {
      color: #d8fbff;
      background: rgba(28, 231, 255, 0.1);
      border: 1px solid rgba(28, 231, 255, 0.16);
      border-radius: 5px;
      padding: 0.08rem 0.32rem;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      overflow-wrap: anywhere;
    }
    pre {
      margin: 14px 0;
      padding: 16px;
      overflow-x: auto;
      border-radius: 8px;
      border: 1px solid rgba(98, 255, 182, 0.22);
      background: #05101a;
    }
    pre code {
      display: block;
      padding: 0;
      border: 0;
      background: transparent;
      color: #c8ffe8;
      line-height: 1.55;
    }
    dl {
      display: grid;
      grid-template-columns: minmax(120px, 180px) 1fr;
      gap: 10px 16px;
      margin: 0;
    }
    dt {
      color: var(--warn);
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    }
    dd {
      margin: 0;
      color: var(--muted);
    }
    .note {
      border-left: 3px solid var(--green);
      padding-left: 14px;
      color: var(--muted);
    }
    footer {
      color: #7fa4b4;
      border-top: 1px solid var(--line);
      padding: 24px 0 34px;
      font-size: 0.92rem;
    }
    @media (max-width: 980px) {
      .grid { grid-template-columns: repeat(2, 1fr); }
      .nav { align-items: flex-start; flex-direction: column; padding: 16px 0; }
      .links { justify-content: flex-start; }
    }
    @media (max-width: 620px) {
      .shell { width: min(100% - 22px, 1120px); }
      main { padding-top: 26px; }
      .grid { grid-template-columns: 1fr; }
      .section { padding: 18px; }
      dl { grid-template-columns: 1fr; gap: 4px; }
      dd { margin-bottom: 10px; }
      .links a { font-size: 0.86rem; }
    }
  </style>
</head>
<body>
  <header>
    <div class="shell nav">
      <a class="brand" href="/">AiSP 新手學習</a>
      <nav class="links" aria-label="主題導覽">
        {% for topic in topics %}
          <a href="{{ topic.path }}" class="{% if active == topic.slug %}active{% endif %}">{{ topic.title }}</a>
        {% endfor %}
      </nav>
    </div>
  </header>
  <main class="shell">
    {{ content|safe }}
  </main>
  <footer>
    <div class="shell">站內離線教材，不載入外部網站、字型、圖片或連結。</div>
  </footer>
</body>
</html>
"""


def render_page(page_title, content, active=""):
    return render_template_string(
        BASE_TEMPLATE,
        page_title=page_title,
        content=content,
        topics=TOPICS,
        active=active,
    )


@app.route("/")
def index():
    cards = "".join(
        f"""
        <a class="card" href="{topic['path']}">
          <div>
            <h2>{topic['title']}</h2>
            <p>{topic['tagline']}</p>
          </div>
          <span>進入主題 / {topic['path']}</span>
        </a>
        """
        for topic in TOPICS
    )
    sections = [
        (
            "學習目標",
            "<p>這個站內教材是給第一次接觸資安的人看的。資安就是保護網站、帳號和資料不要被誤用或偷看的做法。CTF 是 Capture The Flag 的縮寫，這裡指用小題目練習觀察網站行為、找線索、驗證想法的活動。</p>",
        ),
        (
            "使用方式",
            "<p>建議先點一個主題，讀前兩段知道情境，再照例子做小測試。每次操作前先說出你想確認什麼，例如「這個登入框會不會查資料庫」、「curl 會不會停在 302 轉址回應」、「這串文字是不是 Base64」。</p>",
        ),
        (
            "六大主題",
            f"<p>本網站包含六個主題：登入和搜尋可能遇到的 SQL Injection、把輸入變成系統命令的 OS 命令注入、網頁跳轉的 HTTP 轉址與 curl、用瀏覽器工具看原始碼、把文字還原出來的 Base64 編碼，以及 Cookie 與前端信任。每張卡片都會帶你到對應頁面。</p><div class=\"grid\">{cards}</div>",
        ),
        (
            "練習原則",
            "<p>教材會提供通用技巧，但不會揭露任何特定題目的 flag 或完整答案。flag 是練習題最後要找到並提交的文字。Payload 是你為了測試而打進欄位或網址的特殊輸入。請先觀察頁面，想清楚要驗證什麼，再嘗試 payload。</p>",
        ),
        (
            "防禦思維",
            "<p>學會找問題後，也要知道怎麼避免問題。每個主題都會用白話說防禦方式：查資料時把輸入當成資料、不要把使用者輸入直接交給 shell、轉址時不要把秘密放在標頭、不要把秘密藏在前端、以及分清楚編碼和加密。</p>",
        ),
        (
            "關鍵名詞",
            "<dl><dt>瀏覽器</dt><dd>用來開網頁的程式，例如 Chrome、Firefox 或 Safari。</dd><dt>命令列</dt><dd>用打字指揮電腦做事的地方，例如輸入 <code>curl</code> 或 <code>ls</code>。</dd><dt>HTTP 標頭</dt><dd>請求與回應上方的資訊欄位，例如狀態、轉址位置和內容型態。</dd><dt>離線教材</dt><dd>所有文字和樣式都由本站提供，不需要連到外部網站。</dd></dl>",
        ),
    ]
    content = """
    <section class="hero">
      <p class="kicker">LOCAL TRAINING / OFFLINE READY</p>
      <h1>AiSP 新手學習</h1>
      <p class="lead">這是放在站內的入門教材，適合完全沒有資訊或資安基礎的人。每一頁都用「你會看到什麼、可以打什麼、會發生什麼」來帶你理解題目，不需要連到外部網站。</p>
    </section>
    <div class="sections">
    """
    for index, (title, body) in enumerate(sections, start=1):
        content += f"""
        <section class="section">
          <h2><span class="num">{index:02d}</span>{title}</h2>
          {body}
        </section>
        """
    content += "</div>"
    return render_page("首頁", content)


def topic_page(slug):
    page = PAGES[slug]
    content = f"""
    <section class="hero">
      <p class="kicker">TOPIC / {slug}</p>
      <h1>{page["title"]}</h1>
      <p class="lead">{page["subtitle"]}</p>
    </section>
    <div class="sections">
    """
    for index, section in enumerate(page["sections"], start=1):
        content += f"""
        <section class="section">
          <h2><span class="num">{index:02d}</span>{section["title"]}</h2>
          {section["body"]}
        </section>
        """
    content += "</div>"
    return render_page(page["title"], content, active=slug)


@app.route("/sqli")
def sqli():
    return topic_page("sqli")


@app.route("/command-injection")
def command_injection():
    return topic_page("command-injection")


@app.route("/http-redirect")
def http_redirect():
    return topic_page("http-redirect")


@app.route("/view-source")
def view_source():
    return topic_page("view-source")


@app.route("/base64")
def base64_page():
    return topic_page("base64")


@app.route("/cookie")
def cookie_page():
    return topic_page("cookie")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
