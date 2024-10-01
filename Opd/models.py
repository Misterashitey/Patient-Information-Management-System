from django.conf import settings
from django.db import models
from Doctors.models import Doctors
from Patients.models import Patients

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


###################### APPOINTMENTS TO DOC #####################
class Appointments_To_Doctor(models.Model):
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
    problem = models.TextField(max_length=222, blank=True, null=True)
    # select doctor
    doctor_and_dpt = models.ForeignKey(Doctors, on_delete=models.CASCADE, related_name='opd_doc_ship')
    # status
    status = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True, blank=True)
    # vitals
    blood_pressure = models.CharField(max_length=222, default='')
    body_temperature = models.CharField(max_length=222, default='')
    heart_rate = models.CharField(max_length=222, default='')
    respiratory_rate = models.CharField(max_length=222, default='')
    weight = models.CharField(max_length=222, default='')

    def __str__(self):
        return self.patient_id

    class Meta:
        ordering = ["-created"]  # 3
        indexes = [
            models.Index(fields=["-created"]),
        ]


###################### MODEL OF OPD USER #####################
class Opd(models.Model):
    opd_user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="opd", default=''
    )

    class Meta:
        verbose_name = 'OPD'
        verbose_name_plural = 'OPD'

    def __str__(self):
        return f'{self.opd_user.first_name} {self.opd_user.last_name} '

    def display_email(self):
        return self.opd_user.email

    def display_first_name(self):
        return self.opd_user.first_name

    def display_is_active(self):
        return self.opd_user.is_active


######################## Send info to doctor model ############################
class Send_info_and_vitals_to_doc(models.Model):
    # select consulting Room
    consulting_room = models.PositiveIntegerField()
    # status
    status = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True, blank=True)
    # vitals
    blood_pressure = models.CharField(max_length=222, default='')
    body_temperature = models.CharField(max_length=222, default='')
    heart_rate = models.CharField(max_length=222, default='')
    respiratory_rate = models.CharField(max_length=222, default='')
    weight = models.CharField(max_length=222, default='')

    # personal data
    mode_of_payment = models.CharField(max_length=222, blank=True, null=True)
    patient_id = models.CharField(
        max_length=222, blank=True, null=True
    )  # auto Generated
    patient_name = models.CharField(max_length=222, default='')
    phone = models.CharField(max_length=10)
    email = models.EmailField(unique=False, blank=True, null=True)
    address = models.TextField(max_length=222, blank=True, null=True)


    gender = models.CharField(max_length=222,  blank=True, null=True)


    token_number = models.CharField(
        max_length=222, blank=True, null=True
    )  # auto generated




