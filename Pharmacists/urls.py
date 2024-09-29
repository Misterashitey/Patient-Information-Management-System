from django.urls import path
from. import views

app_name = 'pharmacists'

urlpatterns = [
    path('dashboard', views.pharmacists_dashboard, name='pharmacists_dashboard'),

]