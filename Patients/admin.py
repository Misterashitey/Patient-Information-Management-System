from django.contrib import admin
from .models import Patients, Medical_Record

@admin.register(Patients)
class PatientsAdmin(admin.ModelAdmin):
    list_display = ('patient_id', 'name',  'phone',  'gender', 'mode_of_payment',)

@admin.register(Medical_Record)
class Medical_RecordAdmin(admin.ModelAdmin):
    list_display = ('patient_name', 'doctor_and_dpt', 'token_number', )