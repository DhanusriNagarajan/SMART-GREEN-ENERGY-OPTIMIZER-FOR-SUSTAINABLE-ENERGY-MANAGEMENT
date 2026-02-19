from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signin/', views.signin, name='signin'),
    path('signup/', views.signup, name='signup'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('input/', views.input_data, name='input'),
    path('services/', views.services, name='services'),
    path('policies/', views.policies, name='policies'),
    path('recommendations/', views.recommendations, name='recommendations'),
]
