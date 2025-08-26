from django.urls import path
from . import views

app_name = 'titanic_app'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('passengers/', views.passenger_list, name='passenger_list'),
    path('analysis/', views.advanced_analysis, name='advanced_analysis'),
]