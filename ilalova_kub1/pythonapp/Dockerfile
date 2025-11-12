FROM python:3.9-alpine

RUN mkdir -p /app
WORKDIR /app

COPY requirements.txt ./
COPY app.py ./

RUN pip install --requirement requirements.txt

CMD ["python3", "app.py"]
