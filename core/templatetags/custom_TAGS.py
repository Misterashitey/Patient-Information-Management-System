
from django import template
from Receptionists.models import Appointments_To_Opd, Appointments_To_Doc, Send_Info_To_Opd
from Opd.models import Appointments_To_Doctor
from Patients.models import Medical_Record
from Doctors.models import Drugs_To_Pharmacy
from Opd.models import Send_info_and_vitals_to_doc



register = template.Library()



## NOTIFICATIONS (from records)
@register.simple_tag(takes_context=True)
def appts_from_records_to_opd(context):
    request = context['request']
    all_appts = Appointments_To_Opd.objects.filter(opd_person__opd_user=request.user, status=False)
    num_appt_records_to_opd = all_appts.count()
    return num_appt_records_to_opd

# SEND INFO FROM RECEP TO OPD
@register.simple_tag()
def info_to_opd():
    all_info_to_opd = Send_Info_To_Opd.objects.filter( status=False)
    return all_info_to_opd.count()

# SEND INFO FROM OPD TO DOC
@register.simple_tag()
def info_to_doctor():
    all_info_to_doc = Send_info_and_vitals_to_doc.objects.filter( status=False)
    return all_info_to_doc.count()






############################### All appts to doc #########################

## NOTIFICATIONS (from records )
@register.simple_tag(takes_context=True)
def appts_from_records_to_doc(context):
    request = context['request']
    all_appts = Appointments_To_Doc.objects.filter(doc_person__doctor_user=request.user, status=False)
    num_appt_records_to_doc = all_appts.count()
    return num_appt_records_to_doc

# NOTIFICATIONS (from opd)
@register.simple_tag(takes_context=True)
def appts_from_opd_to_doc(context):
    request = context['request']
    all_appts = Appointments_To_Doctor.objects.filter(doctor_and_dpt__doctor_user=request.user, status=False)
    num_appt_opd_to_doc = all_appts.count()
    return num_appt_opd_to_doc

# all nots to doc
@register.simple_tag(takes_context=True)
def all_appts_doc(context):
    request = context['request']
    appts_from_opd = Appointments_To_Doctor.objects.filter(doctor_and_dpt__doctor_user=request.user, status=False)
    num_appts_opd = appts_from_opd.count()
    appts_from_records = Appointments_To_Doc.objects.filter(doc_person__doctor_user=request.user, status=False)
    num_appts_records = appts_from_records.count()
    return num_appts_records + num_appts_opd

################################ All notifications to pharmacy ##############
@register.simple_tag(takes_context=True)
def all_not_pham(context):
    request = context['request']
    notes_to_pham = Drugs_To_Pharmacy.objects.filter(pharmacy_user__pharmacist_user=request.user, status=False)
    num_not_to_pham = notes_to_pham.count()
    return num_not_to_pham


# THE NAME THAT APPEARS WHEN YOU LOG IN
@register.simple_tag(takes_context=True)
def staff_name(context):
    request =  context['request']
    first_name =  request.user.first_name
    last_name = request.user.last_name
    return f"{first_name.title()} {last_name.title()}"



