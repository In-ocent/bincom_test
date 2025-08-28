from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-poll-unit/', views.add_poll_unit, name='add_poll_unit'),
    path('poll/<str:uniqueid>/', views.poll_unit_result, name='poll_unit_result'),
]
