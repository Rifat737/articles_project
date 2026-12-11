import requests
from django.http import HttpResponse
from django.shortcuts import render


def welcome(request):
    return render(request, 'welcome.html')


def api_page(request):
    try:
        response = requests.get('http://217.114.3.133:8001/api/submitData/2/', timeout=5)
        data = response.text
    except requests.RequestException:
        data = 'Сервер API сейчас недоступен. Попробуйте позже.'
    return HttpResponse(data)

def style_page(request):
    return render(request, 'style.html')


