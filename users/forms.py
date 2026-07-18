from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, PasswordChangeForm
from django.core.exceptions import ValidationError
from .models import CustomUser
import re


class StyleFormMixin:
    """Миксин для стилизации форм Bootstrap."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': field.label
            })


class CustomUserCreationForm(StyleFormMixin, UserCreationForm):
    """Форма регистрации с валидацией."""

    email = forms.EmailField(required=True, label='Email')

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'password1', 'password2')

    def clean_email(self):
        """Валидация email."""
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError('Пользователь с таким email уже существует!')
        return email

    def clean_username(self):
        """Валидация username."""
        username = self.cleaned_data.get('username')
        if len(username) < 3:
            raise ValidationError('Имя пользователя должно содержать минимум 3 символа!')
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            raise ValidationError('Имя пользователя может содержать только буквы, цифры и подчёркивания!')
        return username

    def clean_password1(self):
        """Валидация пароля."""
        password = self.cleaned_data.get('password1')
        errors = []

        if len(password) < 8:
            errors.append('Пароль должен содержать минимум 8 символов!')
        if not re.search(r'[A-Z]', password):
            errors.append('Пароль должен содержать хотя бы одну заглавную букву!')
        if not re.search(r'[a-z]', password):
            errors.append('Пароль должен содержать хотя бы одну строчную букву!')
        if not re.search(r'[0-9]', password):
            errors.append('Пароль должен содержать хотя бы одну цифру!')
        if not re.search(r'[!@#$%^&*]', password):
            errors.append('Пароль должен содержать хотя бы один спецсимвол (!@#$%^&*)!')

        if errors:
            raise ValidationError(errors)

        return password


class CustomUserChangeForm(StyleFormMixin, UserChangeForm):
    """Форма изменения данных пользователя."""

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'phone', 'birth_date', 'address')


class CustomPasswordChangeForm(StyleFormMixin, PasswordChangeForm):
    """Форма смены пароля с валидацией."""

    def clean_new_password1(self):
        """Валидация нового пароля."""
        password = self.cleaned_data.get('new_password1')
        errors = []

        if len(password) < 8:
            errors.append('Пароль должен содержать минимум 8 символов!')
        if not re.search(r'[A-Z]', password):
            errors.append('Пароль должен содержать хотя бы одну заглавную букву!')
        if not re.search(r'[a-z]', password):
            errors.append('Пароль должен содержать хотя бы одну строчную букву!')
        if not re.search(r'[0-9]', password):
            errors.append('Пароль должен содержать хотя бы одну цифру!')
        if not re.search(r'[!@#$%^&*]', password):
            errors.append('Пароль должен содержать хотя бы один спецсимвол (!@#$%^&*)!')

        if errors:
            raise ValidationError(errors)

        return password
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'phone', 'birth_date', 'address')


class CustomPasswordChangeForm(StyleFormMixin, PasswordChangeForm):
    """Форма смены пароля с валидацией."""

    def clean_new_password1(self):
        """Валидация нового пароля."""
        password = self.cleaned_data.get('new_password1')
        if len(password) < 8:
            raise ValidationError('Пароль должен содержать минимум 8 символов!')
        if not re.search(r'[A-Z]', password):
            raise ValidationError('Пароль должен содержать хотя бы одну заглавную букву!')
        if not re.search(r'[a-z]', password):
            raise ValidationError('Пароль должен содержать хотя бы одну строчную букву!')
        if not re.search(r'[0-9]', password):
            raise ValidationError('Пароль должен содержать хотя бы одну цифру!')
        return password