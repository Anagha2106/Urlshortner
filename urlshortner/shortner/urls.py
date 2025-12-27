from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.create, name='create'),
    path("success/<str:uid>/", views.success, name="success"),
    path('<str:pk>/', views.go, name='go'),
]