FROM python:3.11-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends iputils-ping \
    && rm -rf /var/lib/apt/lists/*

# 建立非 root 執行使用者：玩家透過命令注入取得的 shell 只有這個使用者的權限，
# 無法以 root 亂搞容器 / 提權。
RUN useradd -r -u 1000 -m -d /home/ctf ctf

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py flag.txt README.md ./

# 權限控制（重點）：
#  - /app 目錄設 555（root 所有，其他人只能讀取/列出/進入，**不可寫**）
#    → ctf 使用者無法在 /app 內新增或刪除檔案，因此無法 `rm flag.txt`。
#  - flag 與程式檔設 444（唯讀）
#    → ctf 可以 `cat flag.txt`（題目預期解），但無法覆寫或竄改。
RUN chown -R root:root /app \
    && chmod 444 /app/app.py /app/flag.txt /app/README.md /app/requirements.txt \
    && chmod 555 /app

# 之後所有程序（含玩家注入的命令）都以非 root 的 ctf 身分執行
USER ctf

EXPOSE 5000

CMD ["python", "app.py"]
