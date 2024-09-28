from django import forms

departments_choice = (
    ('Receptionists', "Receptionists"), ("Doctors", "Doctor"), ('OPD',"OPD"), ('Pharmacists','Pharmacists')


)


class Login_form(forms.Form):
    staff_department = forms.ChoiceField(required=False, choices=departments_choice)
    user_ID = forms.CharField(required=True)
    password = forms.CharField(required=True)
