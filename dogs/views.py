from django.shortcuts import render, get_object_or_404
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
