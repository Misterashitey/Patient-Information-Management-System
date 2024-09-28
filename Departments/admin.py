from django.contrib import admin
from .models import Departments


class DepartmentsAdmin(admin.ModelAdmin):
    list_display = ("department_name_display",)


admin.site.register(Departments, DepartmentsAdmin)
