from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse

# Главная страница с ссылками
def home(request):
    html = """
    <h1>Добро пожаловать!</h1>
    <ul>
        <li><a href="/set-cookie/?username=Аноним">Установить куки (по умолчанию)</a></li>
        <li><a href="/set-cookie/?username=Иван">Установить куки (с именем)</a></li>
        <li><a href="/get-cookie/">Получить куки</a></li>
    </ul>
    """
    return HttpResponse(html)

# Установка куки
def set_cookie_view(request):
    # Получаем username из GET-параметра, если нет — "Аноним"
    username = request.GET.get('username', 'Аноним')

    # Создаём ответ
    response = HttpResponse(f"Куки установлены: username = {username}")

    # Устанавливаем куки с именем, сроком жизни — 1 час (3600 секунд)
    response.set_cookie(
        key='username',
        value=username,
        max_age=3600,           # 1 час
        httponly=True,          # защищает от XSS
        secure=False,           # для локального теста
        samesite='Lax'
    )

    return response

# Получение куки
def get_cookie_view(request):
    # Читаем куки
    username = request.COOKIES.get('username')

    if username:
        message = f"Привет, {username}!"
    else:
        message = "Куки 'username' не найдены."

    return HttpResponse(f"<h2>{message}</h2><br><a href='/'>← На главную</a>")