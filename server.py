from flask import Flask, request, jsonify
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import json
import os
from dotenv import load_dotenv
from flask_cors import CORS

# Загрузка настроек из .env файла
load_dotenv()

app = Flask(__name__)
CORS(app)

# Файл для хранения подписчиков
SUBSCRIBERS_FILE = 'subscribers.json'

# Загрузка подписчиков из файла
def load_subscribers():
    if os.path.exists(SUBSCRIBERS_FILE):
        with open(SUBSCRIBERS_FILE, 'r') as f:
            return json.load(f)
    return []

# Сохранение подписчиков в файл
def save_subscribers(subscribers):
    with open(SUBSCRIBERS_FILE, 'w') as f:
        json.dump(subscribers, f)

# Настройки почты
SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')

# Главная страница
@app.route('/')
def home():
    return jsonify({
        'message': 'Dungeon Saga Mail Server is running!', 
        'endpoints': {
            'subscribe': '/subscribe (POST)',
            'send_emails': '/send_emails (POST)',
            'get_subscribers': '/subscribers (GET)'
        }
    })

@app.route('/subscribe', methods=['POST'])
def subscribe():
    email = request.json.get('email')
    subscribers = load_subscribers()
    
    if email and email not in subscribers:
        subscribers.append(email)
        save_subscribers(subscribers)
        return jsonify({'success': True, 'message': 'Email добавлен'})
    
    return jsonify({'success': False, 'message': 'Email уже существует'})

@app.route('/send_emails', methods=['POST'])
def send_emails():
    subject = request.json.get('subject', '🎉 ОБНОВЛЕНИЕ Dungeon Saga!')
    
    subscribers = load_subscribers()
    results = []
    
    for email in subscribers:
        try:
            # Создаем HTML сообщение
            msg = MIMEMultipart()
            msg['From'] = f"Dungeon Saga Team <{EMAIL_ADDRESS}>"
            msg['To'] = email
            msg['Subject'] = subject
            
            # HTML версия письма
            html_content = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a2a6c, #b21f1f);
            color: #333;
            margin: 0;
            padding: 20px;
        }
        .container {
            max-width: 600px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .header {
            background: linear-gradient(135deg, #fdbb2d, #b21f1f);
            padding: 30px;
            text-align: center;
            color: white;
        }
        .content {
            padding: 30px;
        }
        .button {
            display: inline-block;
            background: linear-gradient(45deg, #FF8E53, #FE6B8B);
            color: white;
            padding: 15px 30px;
            text-decoration: none;
            border-radius: 50px;
            font-weight: bold;
            margin: 20px 0;
        }
        .features {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
        }
        .footer {
            background: #2c3e50;
            color: white;
            padding: 20px;
            text-align: center;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎉 ОБНОВЛЕНИЕ DUNGEON SAGA!</h1>
            <p>Приключение продолжается!</p>
        </div>
        
        <div class="content">
            <h2>Дорогой искатель приключений!</h2>
            <p>Мы рады сообщить, что новое масштабное обновление Dungeon Saga уже доступно!</p>
            
            <div class="features">
                <h3>⚔️ Что нового:</h3>
                <ul>
                    <li><strong>Новые подземелья</strong> с уникальными боссами</li>
                    <li><strong>Улучшенная графика</strong> и анимации</li>
                    <li><strong>Новые классы персонажей</strong> и способности</li>
                    <li><strong>Исправлены ошибки</strong> и улучшена производительность</li>
                </ul>
            </div>
            
            <center>
                <a href="https://ваша-ссылка.ру" class="button">🚀 НАЧАТЬ ИГРАТЬ</a>
            </center>
            
            <p>Не забудьте присоединиться к нашему сообществу чтобы делиться достижениями!</p>
        </div>
        
        <div class="footer">
            <p>С уважением,<br><strong>Команда Dungeon Saga</strong></p>
            <p><small>Если вы не хотите получать уведомления, <a href="#" style="color: #fdbb2d;">отпишитесь здесь</a></small></p>
        </div>
    </div>
</body>
</html>
            """
            
            # Добавляем только HTML версию
            msg.attach(MIMEText(html_content, 'html'))
            
            # Отправляем email
            server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)
            server.quit()
            
            results.append(f"Успешно отправлено на {email}")
        except Exception as e:
            results.append(f"Ошибка отправки на {email}: {str(e)}")
    
    return jsonify({'results': results})

@app.route('/subscribers', methods=['GET'])
def get_subscribers():
    return jsonify(load_subscribers())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
