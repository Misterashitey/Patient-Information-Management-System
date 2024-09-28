from django.urls import path

from . import views

app_name = 'doctors'

urlpatterns = [
    path('dashboard', views.doctors_dashboard, name='doctors_dashboard'),

#
    path('fetch_appointments/<str:appt_type>/', views.fetch_appointments, name='fetch_appointments'),
    path('medical_record_detail/<uuid:token_number>/', views.medical_record_detail, name='medical_record_detail'),
    path('access_medical_records/<int:patient_id>/', views.access_medical_records, name='access_medical_records'),

    path('notification_detail/<str:note_type>/<uuid:token_number>/', views.fetch_single_note_detail, name='notification_detail'),

    path('click_to_complet/<uuid:token_number>/<str:appt_type>/', views.click_to_complete, name="click_to_complete"),








]
