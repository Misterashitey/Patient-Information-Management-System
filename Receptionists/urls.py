from django.urls import path

from . import views

app_name = 'receptionists'
urlpatterns = [
    # PRIMARY
    path("dashboard/", views.receptionists_dashboard, name="receptionists_dashboard"),
    path("all_patients/", views.all_patients, name="all_patients"),
    path("add_patient/", views.add_patient, name="add_patient"),
    path("detail/<int:pk>/", views.patient_detail_view, name="patient_detail_view"),
    path('edit/<int:pk>/', views.edit_patient, name='edit_patient'),
    path('generate_card/<int:pk>/', views.generate_card, name='generate_card'),


    # SECONDARY

    # BOOK ALL APPOINTMENTS
    path(
        "book_appointment/<str:appt_type>/",
        views.book_appointment,
        name="book_appointment",
    ),

    # send info to opd
    path("send_info_to_opd/<int:pk>", views.send_info_to_opd, name="send_info_to_opd"),

    # TRACK INDIVIDUAL APPOINTMENT HISTORY
    path('track_appointment/<int:pk>/<str:appt_type>/',
         views.track_appointment,
         name='track_appointment'),

    # ALL HISTORY
    path('history/<str:appt_type>/',
         views.history,
         name='history'),

    # APPOINTMENT DETAIL (re-schedule / cancel) FORM (available during pending)
    path(
        "appointment_details/<uuid:token_number>/<str:appt_type>/",
        views.appointment_details,
        name="appointment_details",
    ),

# DISPLAY ALL FORMS
    path('display_form/<int:patient_id>/<str:appt_type>/',
         views.display_form,
         name='display_form'),
    # DELETING APPOINTMENTS
    path('delete_appointment/<uuid:token_number>/<str:appt_type>/',
         views.delete_appointment, name='delete_appointment'),

    # EDIT APPOINTMENT

    path('edit_appointment/<uuid:token_number>/<str:appt_type>/',
         views.edit_appointment,
         name='edit_appointment'),


]
