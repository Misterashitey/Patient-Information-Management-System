from django.urls import path

from . import views

app_name = 'receptionists'

urlpatterns = [
    path('receptionists_dashboard', views.receptionists_dashboard, name='receptionists_dashboard'),

    path("detail/<int:pk>/", views.patient_detail_view, name="patient_detail_view"),

]