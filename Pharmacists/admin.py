from django.contrib import admin
from .models import Pharmacists

@admin.register(Pharmacists)
class PharmacistsAdmin(admin.ModelAdmin):
    list_display = ['pharmacist_user']
    raw_id_fields = ["pharmacist_user"]

# Register your models here.
