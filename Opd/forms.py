# forms
from django import forms
from .models import Appointments_To_Doctor, Send_info_and_vitals_to_doc

class Book_appt_TO_DOC_form(forms.ModelForm):
    class Meta:
        model = Appointments_To_Doctor
        fields = ['weight','heart_rate','respiratory_rate','blood_pressure','body_temperature','patient_id', 'appointment_date', 'patient_name' ,'time_slot', 'token_number', 'problem', 'doctor_and_dpt',]
        widgets = {
            'doctor_and_dpt': forms.Select(attrs={'class': 'form-control'}),
        }


class Send_info_and_vitals_to_doc_Form(forms.ModelForm):
    class Meta:
        model = Send_info_and_vitals_to_doc
        fields = ['consulting_room', 'mode_of_payment', 'patient_id' ,'weight','heart_rate','respiratory_rate','blood_pressure','body_temperature','patient_name', 'gender','token_number' ]

from django import forms





