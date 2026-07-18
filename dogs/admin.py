from django.contrib import admin
from .models import Breed, Dog


@admin.register(Breed)
class BreedAdmin(admin.ModelAdmin):
    list_display = ('name', 'origin', 'created_at')
    list_filter = ('origin', 'created_at')
    search_fields = ('name', 'description', 'origin')
    ordering = ('name',)


@admin.register(Dog)
class DogAdmin(admin.ModelAdmin):
    list_display = ('name', 'breed', 'gender', 'age', 'weight', 'owner')
    list_filter = ('breed', 'gender', 'created_at')
    search_fields = ('name', 'breed__name', 'owner__username')
    ordering = ('name',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'breed', 'gender', 'age', 'weight')
        }),
        ('Фото и владелец', {
            'fields': ('photo', 'owner')
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )