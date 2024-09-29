from django import forms
from .models import Patients, Medical_Record


class Add_patient_form(forms.ModelForm):
    class Meta:
        model = Patients
        fields = ['name', 'age', 'gate_of_birth', 'phone', 'email', 'gender', 'address', 'file', 'confirm']

class Diagnoses_observations_medication_form(forms.ModelForm):
    class Meta:
        model = Medical_Record
        fields = ['diagnose', 'observation','drug', 'token_number', 'pharmacy_user', 'patient_name']
