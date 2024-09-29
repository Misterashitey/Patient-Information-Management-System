from django.db import models
from Departments.models import Departments
from django.conf import settings
from Pharmacists.models import Pharmacists

class Doctors(models.Model):
    doctor_user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='doctor', null=True, blank=True)
    department = models.ForeignKey(Departments, on_delete=models.CASCADE, null=True, blank=True)
    consulting_room = models.IntegerField(null=True, blank=True)


    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"

    def __str__(self):
        return f'{self.doctor_user.first_name} {self.doctor_user.last_name}'

    def display_email(self):
        return self.doctor_user.email

    def display_first_name(self):
        return self.doctor_user.first_name

    def display_is_active(self):
        return self.doctor_user.is_active

class Drugs_To_Pharmacy(models.Model):
    patient_name = models.CharField(max_length=222, default='')
    diagnose = models.CharField(max_length=222, default='')
    observation = models.CharField(max_length=222, default='')
    token_number = models.CharField(max_length=222, default='')
    drug = models.CharField(max_length=222, default='')
    status = models.BooleanField(default=False)
    pharmacy_user = models.ForeignKey(Pharmacists, on_delete=models.CASCADE, blank=True, null=True)

