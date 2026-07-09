FROM python:3.11-slim
RUN useradd -r -u 1000 -m -d /home/learn learn
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
USER learn
EXPOSE 5000
CMD ["python", "app.py"]
