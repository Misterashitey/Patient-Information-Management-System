
from .models import Opd
from django.contrib import admin

# Register your models here.
from Opd.models import Appointments_To_Doctor


# Appointments From Opd To Doctor
@admin.register(Appointments_To_Doctor)
class AppointmentsFromOpdToDoctorAdmin(admin.ModelAdmin):
    list_display = ["patient_name", "status", "doctor_and_dpt", "created"]



@admin.register(Opd)
class OpdAdmin(admin.ModelAdmin):
    list_display = ['opd_user', 'display_email', 'display_first_name', 'display_is_active']
    raw_id_fields = ["opd_user"]






# Register your models here.
