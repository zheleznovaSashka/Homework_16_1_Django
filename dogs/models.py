from django.db import models
from django.urls import reverse


class Breed(models.Model):
    """Модель породы собаки."""
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Название породы'
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='Описание'
    )
    origin = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Страна происхождения'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        verbose_name = 'Порода'
        verbose_name_plural = 'Породы'
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('dogs:breed_detail', args=[self.pk])


class Dog(models.Model):
    """Модель собаки."""
    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),
    ]

    name = models.CharField(
        max_length=100,
        verbose_name='Кличка'
    )
    breed = models.ForeignKey(
        Breed,
        on_delete=models.CASCADE,
        related_name='dogs',
        verbose_name='Порода'
    )
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
        verbose_name='Пол'
    )
    age = models.PositiveIntegerField(
        blank=True,
        null=True,
        verbose_name='Возраст (месяцы)'
    )
    weight = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name='Вес (кг)'
    )
    photo = models.ImageField(
        upload_to='dogs/',
        blank=True,
        null=True,
        verbose_name='Фото'
    )
    owner = models.ForeignKey(
        'users.CustomUser',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='dogs',
        verbose_name='Владелец'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        verbose_name = 'Собака'
        verbose_name_plural = 'Собаки'
        ordering = ['name']

    def __str__(self):
        return f'{self.name} ({self.breed.name})'

    def get_absolute_url(self):
        return reverse('dogs:dog_detail', args=[self.pk])