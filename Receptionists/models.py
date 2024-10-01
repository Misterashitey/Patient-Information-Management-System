from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings

from Doctors.models import Doctors
from Opd.models import Opd

TIME_CHOICES = [
    ("10AM-11AM", "10AM-11AM"),
    ("11AM-12AM", "11AM-12AM"),
    ("12PM-01AM", "12PM-01AM"),
    ("2PM-3PM", "2PM-3PM"),
    ("3PM-4PAM", "3PM-4PM"),
    ("4PM-5PM", "4PM-5PM"),
    ("6PM-7PM", "6PM-7PM"),
    ("7PM-8PM", "7PM-8PM"),
    ("8PM-9PM", "8PM-9PM"),
]

###################### APPOINTMENTS TO OPD #####################

class Appointments_To_Opd(models.Model):
    # personal data
    patient_id = models.CharField(
        max_length=222, blank=True, null=True
    )  # auto Generated
    patient_name = models.CharField(max_length=222, default='')
    appointment_date = models.DateField(verbose_name="Appointment Date")
    time_slot = models.CharField(max_length=222, choices=TIME_CHOICES)
    token_number = models.CharField(
        max_length=222, blank=True, null=True
    )  # auto generated
    info = models.TextField(max_length=222, blank=True, null=True)
    opd_person = models.ForeignKey(Opd, on_delete=models.CASCADE, related_name='receptionists_opd_appoint_ship')
    status = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True, blank=True)


###################### APPOINTMENTS TO DOC #####################
class Appointments_To_Doc(models.Model):
    # personal data
    patient_id = models.CharField(
        max_length=222, blank=True, null=True
    )  # auto Generated
    patient_name = models.CharField(max_length=222, default='')
    appointment_date = models.DateField(verbose_name="Appointment Date")
    time_slot = models.CharField(max_length=222, choices=TIME_CHOICES)
    token_number = models.CharField(
        max_length=222, blank=True, null=True
    )  # auto generated
    info = models.TextField(max_length=222, blank=True, null=True)
    doc_person = models.ForeignKey(Doctors, on_delete=models.CASCADE, related_name='receptionists_doc_appoint_ship')
    status = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True, blank=True)

class Send_Info_To_Opd(models.Model):
    patient = models.CharField(max_length=222, blank=True, null=True)
    patient_id = models.CharField(max_length=222, blank=True, null=True)
    phone = models.CharField(max_length=222, blank=True, null=True)
    mode_of_payment =models.CharField(max_length=222, blank=True, null=True)
    status = models.BooleanField(default=False)
    token_number = models.CharField(max_length=222, blank=True, null=True)


###################### Record User Model #####################
class Receptionists(models.Model):
    receptionists_user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='receptionists', default='')

    class Meta:
        verbose_name = 'receptionist'
        verbose_name_plural = 'receptionists'

    def __str__(self):
        return f"{self.receptionists_user.first_name} {self.receptionists_user.last_name}"




