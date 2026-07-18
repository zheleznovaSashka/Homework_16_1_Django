from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Dog, Breed


def dog_list(request):
    """Представление для списка всех собак."""
    dogs = Dog.objects.select_related('breed', 'owner').all()
    context = {
        'dogs': dogs,
        'title': 'Все собаки'
    }
    return render(request, 'dogs/dog_list.html', context)


def breed_list(request):
    """Представление для списка всех пород."""
    breeds = Breed.objects.all()
    context = {
        'breeds': breeds,
        'title': 'Все породы'
    }
    return render(request, 'dogs/breed_list.html', context)


def breed_detail(request, pk):
    """Представление для детальной информации о породе."""
    breed = get_object_or_404(Breed, pk=pk)
    dogs = breed.dogs.all()
    context = {
        'breed': breed,
        'dogs': dogs,
        'title': f'Порода: {breed.name}'
    }
    return render(request, 'dogs/breed_detail.html', context)


def dog_detail(request, pk):
    """Представление для детальной информации о собаке."""
    dog = get_object_or_404(Dog, pk=pk)
    context = {
        'dog': dog,
        'title': f'Собака: {dog.name}'
    }
    return render(request, 'dogs/dog_detail.html', context)


# ============ CRUD для собак ============

def dog_create(request):
    """Представление для создания новой собаки."""
    if request.method == 'POST':
        # Получаем данные из формы
        name = request.POST.get('name')
        breed_id = request.POST.get('breed')
        gender = request.POST.get('gender')
        age = request.POST.get('age')
        weight = request.POST.get('weight')
        owner_id = request.POST.get('owner')

        # Создаём собаку
        breed = get_object_or_404(Breed, pk=breed_id) if breed_id else None
        dog = Dog.objects.create(
            name=name,
            breed=breed,
            gender=gender,
            age=age if age else None,
            weight=weight if weight else None,
            owner_id=owner_id if owner_id else None
        )
        messages.success(request, f'Собака "{dog.name}" успешно создана!')
        return redirect('dogs:dog_detail', pk=dog.pk)

    # GET запрос - показываем форму
    breeds = Breed.objects.all()
    context = {
        'breeds': breeds,
        'title': 'Добавить собаку'
    }
    return render(request, 'dogs/dog_form.html', context)


def dog_update(request, pk):
    """Представление для обновления информации о собаке."""
    dog = get_object_or_404(Dog, pk=pk)

    if request.method == 'POST':
        # Обновляем данные
        dog.name = request.POST.get('name', dog.name)
        breed_id = request.POST.get('breed')
        if breed_id:
            dog.breed = get_object_or_404(Breed, pk=breed_id)
        dog.gender = request.POST.get('gender', dog.gender)
        dog.age = request.POST.get('age') or None
        dog.weight = request.POST.get('weight') or None
        dog.owner_id = request.POST.get('owner') or None
        dog.save()

        messages.success(request, f'Собака "{dog.name}" успешно обновлена!')
        return redirect('dogs:dog_detail', pk=dog.pk)

    # GET запрос - показываем форму с данными
    breeds = Breed.objects.all()
    context = {
        'dog': dog,
        'breeds': breeds,
        'title': f'Редактировать: {dog.name}'
    }
    return render(request, 'dogs/dog_form.html', context)


def dog_delete(request, pk):
    """Представление для удаления собаки."""
    dog = get_object_or_404(Dog, pk=pk)

    if request.method == 'POST':
        dog_name = dog.name
        dog.delete()
        messages.success(request, f'Собака "{dog_name}" успешно удалена!')
        return redirect('dogs:dog_list')

    context = {
        'dog': dog,
        'title': f'Удалить: {dog.name}'
    }
    return render(request, 'dogs/dog_confirm_delete.html', context)
