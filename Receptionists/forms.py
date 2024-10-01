from django import forms
from django.core.exceptions import ValidationError
from. models import Appointments_To_Opd, Appointments_To_Doc


class Book_appt_To_Opd_form(forms.ModelForm):
    class Meta:
        model = Appointments_To_Opd
        fields = ['patient_id', 'patient_name', 'appointment_date', 'time_slot', 'token_number','info','opd_person']
        widgets = {
            'opd_person': forms.Select(attrs={'class': 'form-control'}),
        }

class Book_appt_To_Doc_form(forms.ModelForm):
    class Meta:
        model =  Appointments_To_Doc
        fields = ['patient_id', 'patient_name', 'appointment_date', 'time_slot', 'token_number','info','doc_person']
        widgets = {
            'doc_person': forms.Select(attrs={'class': 'form-control'}),
        }



################# SEARCH PATIENT FORM (on dashboard) ####################
patient_choice = (
    ('name', 'Name'), ('identification_number', 'ID')
)
class search_patient_form(forms.Form):
    search = forms.CharField(required=True)
    name_or_id = forms.ChoiceField(required=True, choices=patient_choice)

    def clean_search(self):
        search = self.cleaned_data.get('search')
        name_or_id = self.cleaned_data.get('name_or_id')

        if name_or_id == 'identification_number' and not search.isdigit():
            raise ValidationError('Please enter a valid name')

        if name_or_id == 'name' and not search.isalpha():
            raise ValidationError("Please enter a valid namer")

        return search
