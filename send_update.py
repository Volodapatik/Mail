import requests
import json

def send_update_notification():
    url = "http://127.0.0.1:5000/send_emails"
    
    data = {
        "subject": "🎉 Обновление Dungeon Saga уже доступно!",
        "message": """Дорогой игрок!

Мы рады сообщить, что новое обновление Dungeon Saga уже доступно!

Что нового:
- Новые уровни и боссы
- Улучшенная графика
- Исправлены ошибки

Заходите играть: https://ваша-ссылка.ру

С уважением,
Команда Dungeon Saga"""
    }
    
    response = requests.post(url, json=data)
    return response.json()

# Запуск отправки
if __name__ == "__main__":
    result = send_update_notification()
    print("Результаты отправки:")
    for res in result['results']:
        print(f"- {res}")
