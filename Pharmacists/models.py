from django.db import models
from django.conf import settings

class Pharmacists(models.Model):
    pharmacist_user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='pharma', null=True, blank=True)

    class Meta:
        verbose_name = "Pharmacist"
        verbose_name_plural = "Pharmacists"

    def __str__(self):
        return f'{self.pharmacist_user.first_name} {self.pharmacist_user.last_name}'
