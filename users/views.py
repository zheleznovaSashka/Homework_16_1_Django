from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import CustomUser
from .forms import CustomUserCreationForm, CustomUserChangeForm, CustomPasswordChangeForm


def home(request):
    """Главная страница."""
    return render(request, 'users/home.html')


def register(request):
    """Регистрация нового пользователя."""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            # Отправка письма о регистрации
            send_mail(
                subject='Добро пожаловать в Dogs App!',
                message=f'Здравствуйте, {user.username}!\n\n'
                        f'Вы успешно зарегистрировались в Dogs App.\n'
                        f'Теперь вы можете заходить в свой аккаунт и добавлять питомцев.\n\n'
                        f'С уважением,\nКоманда Dogs App',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=True,
            )

            messages.success(request, f'Аккаунт "{user.username}" успешно создан!')
            return redirect('users:login')
    else:
        form = CustomUserCreationForm()

    return render(request, 'users/register.html', {'form': form})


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


@login_required
def profile_edit(request):
    """Редактирование профиля пользователя."""
    if request.method == 'POST':
        form = CustomUserChangeForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль успешно обновлён!')
            return redirect('users:profile')
    else:
        form = CustomUserChangeForm(instance=request.user)

    context = {
        'form': form,
        'title': 'Редактировать профиль'
    }
    return render(request, 'users/profile_edit.html', context)


@login_required
def password_change(request):
    """Смена пароля."""
    if request.method == 'POST':
        form = CustomPasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Пароль успешно изменён!')
            return redirect('users:profile')
    else:
        form = CustomPasswordChangeForm(request.user)

    context = {
        'form': form,
        'title': 'Смена пароля'
    }
    return render(request, 'users/password_change.html', context)