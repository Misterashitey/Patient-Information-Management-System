from django.contrib import admin
from .models import Doctors

@admin.register(Doctors)
class DoctorsAdmin(admin.ModelAdmin):
    list_display = ['doctor_user', 'display_email', 'display_first_name', 'display_is_active', 'department', 'consulting_room']
    raw_id_fields = ["doctor_user", 'department']

