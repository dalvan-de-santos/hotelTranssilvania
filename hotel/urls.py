from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('painel/', views.painel, name='painel'),
    path('create_guest/', views.create_guest, name='create_guest'),
    path('room_available/', views.room_available, name='room_available'),
    path('create_vacancy/', views.create_vacancy, name='create_vacancy'),
    path('create_contract/', views.create_contract, name='create_contract'),
    path('create_consumption/', views.create_consumption, name='create_consumption'),
    path('end_contract/', views.end_contract, name='end_contract'),
]