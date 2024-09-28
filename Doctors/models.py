from django.db import models
from Departments.models import Departments
from django.conf import settings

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
