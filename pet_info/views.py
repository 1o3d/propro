from django.shortcuts import render
from django.http import HttpResponse
from .models import pet


def pets(request):
    return render(request, 'pet_info.html')


def dog(request):
    return render(request, 'doggy.html')


def cat(request):
    vax = (pet.objects.get(species='cat')).is_vaccinated
    date = (pet.objects.get(species='cat')).date
    context = {
        'vax': vax,
        'date': date,
    }
    return render(request, 'cat.html', context)