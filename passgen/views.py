import random
from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def passgen(request):
    try:
        length = int(request.GET.get('length', 10))
    except (TypeError, ValueError):
        length = 10
    length = max(6, min(length, 13))
    characters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    password = ''.join(random.choice(characters) for _ in range(length))
    return render(request, 'password.html', {'password': password})