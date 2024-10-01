from django.contrib import admin
from .models import Receptionists
from .models import Appointments_To_Doc, Appointments_To_Opd, Send_Info_To_Opd


# Appointments From receptionists To Opd
@admin.register(Appointments_To_Opd)
class Appointments_To_OpdAdmin(admin.ModelAdmin):
    list_display = ["patient_name", "status", "appointment_date", "opd_person"]
    raw_id_fields = ['opd_person']

# Appointments From receptionists To doc
@admin.register(Appointments_To_Doc)
class Appointments_To_DocAdmin(admin.ModelAdmin):
    list_display = ["patient_name", "status", "appointment_date", "doc_person"]
    raw_id_fields = ['doc_person']

@admin.register(Send_Info_To_Opd)
class Send_Info_To_OpdAdmin(admin.ModelAdmin):
    list_display = ["patient", "mode_of_payment", "status"]



###################### REGISTERING Record User Model #####################
@admin.register(Receptionists)
class ReceptionistsAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email',  'status']
    raw_id_fields = ["receptionists_user"]

    @admin.display(description='Email')
    def email(self, obj):
        return obj.receptionists_user.email

    @admin.display(description='Full Name')
    def full_name(self, obj):
        return f"{obj.receptionists_user.first_name} {obj.receptionists_user.last_name}"

    @admin.display(description='Status')
    def status(self, obj):
        return obj.receptionists_user.is_active





