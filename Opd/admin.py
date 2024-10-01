
from .models import Opd
from django.contrib import admin

# Register your models here.
from Opd.models import Appointments_To_Doctor, Send_info_and_vitals_to_doc


# Appointments From Opd To Doctor
@admin.register(Appointments_To_Doctor)
class AppointmentsFromOpdToDoctorAdmin(admin.ModelAdmin):
    list_display = ["patient_name", "status", "doctor_and_dpt", "created"]

# Send info to doctor
@admin.register(Send_info_and_vitals_to_doc)
class Send_info_and_vitals_to_docAdmin(admin.ModelAdmin):
    list_display = ["patient_name", "mode_of_payment", "status", "blood_pressure","consulting_room","token_number"]



@admin.register(Opd)
class OpdAdmin(admin.ModelAdmin):
    list_display = ['opd_user', 'display_email', 'display_first_name', 'display_is_active']
    raw_id_fields = ["opd_user"]






# Register your models here.
