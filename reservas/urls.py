from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_salas, name='lista_salas'),
    path('reservar/<int:sala_id>/', views.reservar_sala, name='reservar_sala'),
]