from django import forms
from .models import Drugs_To_Pharmacy


class Drugs_To_Pharmacy_Form(forms.ModelForm):
    class Meta:
        model = Drugs_To_Pharmacy
        fields = ['patient_name', 'diagnose', 'observation','token_number', 'drug']