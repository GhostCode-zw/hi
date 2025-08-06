from django.urls import path
from . import views

app_name = 'ssb_loans'

urlpatterns = [
    path('', views.ssb_calculator, name='calculator'),
    path('history/', views.ssb_history, name='history'),
]
