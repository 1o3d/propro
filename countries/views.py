from django.shortcuts import render
from django.http import HttpResponse


def countries(requests):
    return render(requests, 'country.html')
def ind(requests):
    return render(requests, 'india.html')

def can(requests):
    return HttpResponse('WORK IN PROGRESS')
