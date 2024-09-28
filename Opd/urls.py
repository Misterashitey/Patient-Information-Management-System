from django.urls import path
from . import views

app_name = 'Opd'

urlpatterns = [
    path('opd_dashboard', views.opd_dashboard, name='opd_dashboard'),


]