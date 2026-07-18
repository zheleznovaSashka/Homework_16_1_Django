"""
Скрипт для создания суперпользователя.
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()


def create_superuser():
    """Создание суперпользователя."""
    username = 'admin'
    email = 'admin@example.com'
    password = 'admin123'

    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(
            username=username,
            email=email,
            password=password
        )
        print(f"✅ Суперпользователь '{username}' создан!")
    else:
        print(f"⚠️ Суперпользователь '{username}' уже существует.")


if __name__ == '__main__':
    create_superuser()