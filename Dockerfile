FROM python:3.12-trixie
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY bot.py .
WORKDIR /root
CMD ["python", "/app/bot.py"]
