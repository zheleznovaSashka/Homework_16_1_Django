from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser


def home(request):
    """Главная страница."""
    return render(request, 'users/home.html')


def register(request):
    """Регистрация нового пользователя."""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Проверка паролей
        if password1 != password2:
            messages.error(request, 'Пароли не совпадают!')
            return render(request, 'users/register.html')

        # Проверка существования пользователя
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Пользователь с таким именем уже существует!')
            return render(request, 'users/register.html')

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Пользователь с таким email уже существует!')
            return render(request, 'users/register.html')

        # Создаём пользователя
        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password1
        )
        user.save()

        messages.success(request, f'Аккаунт "{username}" успешно создан!')
        return redirect('users:login')

    return render(request, 'users/register.html')


def user_login(request):
    """Вход в аккаунт."""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Добро пожаловать, {username}!')
            return redirect('users:home')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль!')

    return render(request, 'users/login.html')


@login_required
def user_logout(request):
    """Выход из аккаунта."""
    logout(request)
    messages.success(request, 'Вы вышли из аккаунта.')
    return redirect('users:home')


@login_required
def profile(request):
    """Просмотр профиля пользователя."""
    user = request.user
    context = {
        'user': user,
        'title': 'Мой профиль'
    }
    return render(request, 'users/profile.html', context)