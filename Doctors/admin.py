from django.contrib import admin
from .models import Doctors, Drugs_To_Pharmacy

@admin.register(Doctors)
class DoctorsAdmin(admin.ModelAdmin):
    list_display = ['doctor_user', 'display_email', 'display_first_name', 'display_is_active', 'department', 'consulting_room']
    raw_id_fields = ["doctor_user", 'department']

@admin.register(Drugs_To_Pharmacy)
class Drugs_To_PharmacyAdmin(admin.ModelAdmin):
    list_display = ['diagnose', 'drug', 'pharmacy_user','status']
