## Запуск проекта (локально, Windows PowerShell)

Требования:
- Python 3.10+  
- PostgreSQL (создайте базу и пользователя)  
- Git

1) Подготовить окружение (в корне репозитория D:\Python\spd-diplom):
```powershell
Set-Location D:\Python\spd-diplom
. .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2) Переменные окружения (пример, временно в сессии PowerShell):
```powershell
$env:DJANGO_SECRET_KEY = "replace_with_secure_key"
$env:DB_NAME = "dj_diplom"
$env:DB_USER = "dbuser"
$env:DB_PASSWORD = "dbpassword"
$env:DB_HOST = "localhost"
$env:DB_PORT = "5432"
```
(Настройку DATABASES можно сделать через эти переменные в social_network/settings.py — не коммитите секреты.)

3) Миграции и запуск:
```powershell
python social_network\manage.py makemigrations
python social_network\manage.py migrate
python social_network\manage.py createsuperuser
python social_network\manage.py runserver
```

4) Media (разработка)
- MEDIA_ROOT = BASE_DIR / 'media' — убедитесь, что DEBUG = True для автоматической раздачи media (urls.py: static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)).

5) Как тестировать API
- Админка: http://127.0.0.1:8000/admin/  
- GET список постов: http://127.0.0.1:8000/api/posts/  
- Файл с примерами запросов: tests.http (VS Code REST Client)

Примеры (curl, Windows PowerShell — используйте curl.exe):
- GET список:
```
curl.exe http://127.0.0.1:8000/api/posts/
```
- Создать пост с фото (автор=artyom, пароль=1):
```
curl.exe -u artyom:1 -X POST "http://127.0.0.1:8000/api/posts/" -F "text=Тестовый пост с фото" -F "image=@D:\photo_2.jpg" -v
```
- Получить Base64 для REST Client (PowerShell):
```powershell
[Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes("user:pass"))
```

6) Что НЕ коммитить
- .venv/  
- директория media/ (загруженные файлы)  
- локальные БД, секреты (SECRET_KEY, credentials)

#Примеры запросов REST Client

### Список постов (публичный)
GET http://127.0.0.1:8000/api/posts/ HTTP/1.1

###

### Детали поста (публичный)
GET http://127.0.0.1:8000/api/posts/1/ HTTP/1.1

###

### Создать пост (json, авторизуйся Basic auth)
# Замените BASE64_USER на base64("username:password") вашего пользователя
POST http://127.0.0.1:8000/api/posts/ HTTP/1.1
Authorization: Basic BASE64_USER
Content-Type: application/json

{
  "text": "Тестовый пост через REST Client"
}

###

### Добавить комментарий
POST http://127.0.0.1:8000/api/comments/ HTTP/1.1
Authorization: Basic BASE64_USER
Content-Type: application/json

{
  "post": 1,
  "text": "Пиши ещё!"
}

###

### Добавить лайк
POST http://127.0.0.1:8000/api/likes/ HTTP/1.1
Authorization: Basic BASE64_USER
Content-Type: application/json

{
  "post": 1
}



#Примеры запросов curl

curl.exe -u username:password -X POST "http://127.0.0.1:8000/api/posts/" -F "text=Тестовый пост с фото" -F "image=@D:\Python\spd-diplom\photo_2.jpg" -v