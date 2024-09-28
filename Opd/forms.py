# forms
from django import forms
from .models import Appointments_To_Doctor

class Book_appt_TO_DOC_form(forms.ModelForm):
    class Meta:
        model = Appointments_To_Doctor
        fields = ['weight','heart_rate','respiratory_rate','blood_pressure','body_temperature','patient_id', 'appointment_date', 'patient_name' ,'time_slot', 'token_number', 'problem', 'doctor_and_dpt',]
        widgets = {
            'doctor_and_dpt': forms.Select(attrs={'class': 'form-control'}),
        }




from django import forms





