from django.urls import path
from . import views

app_name = 'pensions'

urlpatterns = [
    path('', views.pension_calculator, name='calculator'),
    path('history/', views.pension_history, name='history'),
]
