from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('api/', views.api_page, name='api_page'),
]
