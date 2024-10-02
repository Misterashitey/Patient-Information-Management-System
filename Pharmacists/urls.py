from django.urls import path
from. import views

app_name = 'pharmacists'

urlpatterns = [
    path("receive_info", views.receive_info, name='receive_info'),
    path('dashboard', views.pharmacists_dashboard, name='pharmacists_dashboard'),

    path('drug_list', views.drug_list, name='drug_list'),

    path('fetch_appointments/<str:appt_type>/', views.fetch_appointments, name='fetch_appointments'),

    path('click_to_complet/<uuid:token_number>/<str:appt_type>/', views.click_to_complete, name="click_to_complete"),

]