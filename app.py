# 1. Подключаем нужные библиотеки
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import openai
import os

# 2. Создаем само приложение
app = FastAPI()

# 3. Здесь позже спрячем наш API-ключ
openai.api_key = os.getenv("OPENAI_API_KEY")

# 4. Это простой код для веб-странички с чатом
html_form = """
<!DOCTYPE html>
<html>
<head><title>Чат с ИИ-Другом</title></head>
<body>
    <h2>Твой друг Дима (в разработке)</h2>
    <div id="chat"></div>
    <input type="text" id="msg" placeholder="Напиши сообщение...">
    <button onclick="send()">Отправить</button>
    <script>
        async function send() {
            let msg = document.getElementById('msg').value;
            let response = await fetch('/ask?q=' + msg);
            let data = await response.json();
            document.getElementById('chat').innerHTML += '<p><b>Ты:</b> ' + msg + '</p>';
            document.getElementById('chat').innerHTML += '<p><b>Друг:</b> ' + data.answer + '</p>';
        }
    </script>
</body>
</html>
"""

# 5. Когда заходим на сайт, показываем эту страницу
@app.get("/")
def get():
    return HTMLResponse(html_form)

# 6. Здесь ИИ будет придумывать ответ
@app.get("/ask")
def ask(question: str):
    # Эта часть пока просто заглушка
    return {"answer": f"Ты спросил: {question}. Я пока учусь отвечать!"}