from django.urls import path
from . import views

app_name = 'Opd'


urlpatterns = [

    # FETCH APP APPOINTMENTS
    path('fetch_appointments/<str:appt_type>/', views.fetch_appointments, name='fetch_appointments'),
    # PRIMARY
    path("dashboard/", views.opd_dashboard, name="opd_dashboard"),

    # APPOINTMENT TO COMPLETE
    path('click_to_complet/<uuid:token_number>/<str:appt_type>/', views.click_to_complete, name="click_to_complete"),


    # SECONDARY

    # ALL APPOINTMENT HISTORY
    path('history/<str:appt_type>/',
         views.history,
         name='history'),

    path('edit_appointment/<uuid:token_number>/',
         views.edit_appointment,
         name='edit_appointment'),

    # DISPLAY ALL FORMS
    path('display_form/<int:patient_id>/<str:appt_type>/',
         views.display_form,
         name='display_form'),

        # TRACK INDIVIDUAL APPOINTMENT HISTORY
    path('track_appointment/<int:pk>/<str:appt_type>/',
     views.track_appointment,
     name='track_appointment'),

    # APPOINTMENT DETAIL (re-schedule / cancel) FORM (available during pending)
    path(
        "appointment_details/<uuid:token_number>/<str:appt_type>/",
        views.appointment_details,
        name="appointment_details",
    ),

    # BOOK ALL APPOINTMENTS
    path(
        "book_appointment/<str:appt_type>/",
        views.book_appointment,
        name="book_appointment",
    ),

    # DELETING AN APPOINTMENT
    path('delete_appointment/<uuid:token_number>/<str:appt_type>',
         views.delete_appointment,
         name='delete_appointment'),

]