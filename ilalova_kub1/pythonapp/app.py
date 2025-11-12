from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "Запуск Python микросервиса! Контейнер: " + os.environ.get('HOSTNAME', 'неизвестен')

@app.route('/health')
def health():
    return {"состояние": "активно"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
