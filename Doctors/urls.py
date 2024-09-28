from django.urls import path

from . import views

app_name = 'doctors'

urlpatterns = [
    path('doctors_dashboard', views.doctors_dashboard, name='doctors_dashboard'),


]