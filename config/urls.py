# Место для кода: /config/urls.py (полностью заменить)

from django.contrib import admin
from django.urls import path, include
from api.views import get_routes  # <--- 1. ИМПОРТИРУЕМ НОВОЕ ПРЕДСТАВЛЕНИЕ

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('', get_routes, name='routes'), # <--- 2. ДОБАВЛЯЕМ ПУТЬ ДЛЯ ГЛАВНОЙ СТРАНИЦЫ
]