from datetime import date
from django.db import models
from django.urls import reverse
from  Doctors.models import Doctors
import datetime
from Pharmacists.models import Pharmacists

GENDER_CHOICES = [
    ("Male", "Male"),
    ("Female", "Female"),
]

PAYMENT_CHOICES = [
    ("Insurance", "Insurance"),
    ("Bank", "Bank"),
    ("Direct", "Direct"),
]


# Create your models here.
class Patients(models.Model):
    mode_of_payment = models.CharField(max_length=222, choices=PAYMENT_CHOICES, blank=True)
    patient_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=223)
    age = models.CharField(help_text="age of patient ", blank=False, max_length=3)
    phone = models.CharField(max_length=10)
    last_visit = models.DateField(
        default=date.today, blank=True, null=True, verbose_name="date of last visit"
    )
    status = models.CharField(max_length=222, default="available")
    email = models.EmailField(unique=False, blank=True, null=True)
    address = models.TextField(max_length=222, blank=True, null=True)

    gate_of_birth = models.DateField(verbose_name="patient's date of birth")
    gender = models.CharField(max_length=222, choices=GENDER_CHOICES, blank=False)


    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return self.name
# ABILITIES


    def track_appointment(self):
        return reverse('opd:track_appointment', args=[self.pk, 'appt_type'])

    def generate_card(self):
        return reverse('receptionists:generate_card', args=[self.pk])

    def patient_detail(self):
        return reverse('receptionists:patient_detail_view', args=[self.pk])

    def display_form(self):
        return reverse('opd:display_form', args=[self.pk, 'appt_type'])


class Medical_Record(models.Model):
    # data taken from opd to doc
    patient_id = models.CharField(
        max_length=222, blank=True, null=True
    )
    appointment_date = models.DateField(verbose_name="Appointment Date")

    patient_name = models.CharField(
        max_length=222, blank=True, null=True
    )
    token_number = models.CharField(
        max_length=222, blank=True, null=True
    )
    problem = models.TextField(max_length=222, blank=True, null=True)
    # select doctor
    doctor_and_dpt = models.ForeignKey(Doctors, on_delete=models.CASCADE, related_name='records_ship')
    blood_pressure = models.CharField(max_length=222, default='')
    body_temperature = models.CharField(max_length=222, default='')
    heart_rate = models.CharField(max_length=222, default='')
    respiratory_rate = models.CharField(max_length=222, default='')
    weight = models.CharField(max_length=222, default='')

    # DIAGNOSIS taken from doc
    diagnose = models.CharField(max_length=222, default='')
    observation = models.CharField(max_length=222, default='')
    drug = models.CharField(max_length=222, default='')

    # Lab test results
    plasma_protein = models.CharField(max_length=222, default='')
    hemoglobin = models.CharField(max_length=222, default='')
    red_blood_cells = models.CharField(max_length=222, default='')
    white_blood_cells = models.CharField(max_length=222, default='')

    # Default satus
    status = models.BooleanField(default=False)

    pharmacy_user = models.ForeignKey(Pharmacists, on_delete=models.CASCADE, blank=True, null=True)




