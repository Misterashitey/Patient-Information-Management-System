from django.db.models import QuerySet
from Receptionists.forms import search_patient_form
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from Patients.models import Patients, Medical_Record

from django.views.decorators.http import require_POST
from .forms import Book_appt_TO_DOC_form, Send_info_and_vitals_to_doc_Form
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from .models import Appointments_To_Doctor
from Receptionists.models import Appointments_To_Opd, Appointments_To_Doc, Send_Info_To_Opd

import uuid

def generate_uuid():
    return uuid.uuid4()

#################  fetch all appointments from records ################
def fetch_appointments(request, appt_type):
    if appt_type == 'fet_fro_rec':
        all_appointments = Appointments_To_Opd.objects.filter(opd_person__opd_user=request.user, status=False)
        context = {'all_appointments': all_appointments}
        return render(request, 'opd/fet_appt_fro_rec.html', context)


#################### click to complete ##################
def click_to_complete(request, token_number,  appt_type, ):
    if appt_type == 'fet_fro_rec':
        appt_to_complete = get_object_or_404(Appointments_To_Opd, token_number=token_number)
        appt_to_complete.status = True
        appt_to_complete.save()
        messages.success(request, 'Successfully completed the Appointment')
        return redirect('opd:fetch_appointments', appt_type= appt_type)








##########################    ALL APPOINTMENT HISTORY (unit to unit) ####################
def history(request, appt_type):
    #  APPOINTMENT HISTORY FROM OPD TO DOC
    if appt_type == 'his_to_doc':
        all_appointments = Appointments_To_Doctor.objects.all()


        context = {"all_appointments": all_appointments, }
        return render(request, "opd/appt_his_doc.html", context)



######################################### RESCHEDULE APPOINTMENT ####################
def edit_appointment(request, token_number):
    appointment_to_edit = get_object_or_404(Appointments_To_Doctor, token_number=token_number)


    if request.method == 'POST':

        form = Book_appt_TO_DOC_form(request.POST, instance=appointment_to_edit)
        if form.is_valid():
            updated_appointment = form.save()
            messages.success(request, f"Appointment updated successfully")
            return redirect('opd:appointment_details', token_number=updated_appointment.token_number, appt_type ='det_to_doc')

########## show reschedule form to make changes #############
#### if you click on reschedule, it comes  ( the template that contains cancel and reschedule )

    else:
        form = Book_appt_TO_DOC_form(instance=appointment_to_edit)

        return render(request, 'opd/resc_appt_doc.html', {"form":form, "appointment_to_edit":appointment_to_edit})






#############################  DISPLAY ALL APPOINTMENT FORMS #######################
def display_form(request, patient_id, appt_type):
    # display opd_doc appointment form
    if appt_type == 'dis_to_doc':
        form = Book_appt_TO_DOC_form()
        patient = get_object_or_404(Patients, pk=patient_id)
        token = generate_uuid()
        context = {'form':form, 'token':token, 'patient':patient}
        return render(request, 'opd/book_appt_doc.html', context)

    elif appt_type == 'sen_inf_doc':
        form = Send_info_and_vitals_to_doc_Form()
        patient = get_object_or_404(Patients, pk=patient_id)
        token = generate_uuid()
        context = {'form':form, 'token':token, 'patient':patient}
        return render(request, 'opd/send_info_doc.html', context)













#################### display form to send to doctor ##################
def display_form_to_send_to_doc(request, token_number, pk):
    form = Send_info_and_vitals_to_doc_Form()
    patient = get_object_or_404(Patients, pk=pk)
    token = token_number
    context = {'form': form, 'token': token, 'patient': patient}
    return render(request, 'opd/send_info_doc.html', context)


################### TRACKING APPOINTMENT HISTORY OF INDIVIDUAL PATIENTS #########################
def track_appointment(request, pk, appt_type):
    if appt_type == 'tra_to_doc':
        all_appointments = Appointments_To_Doctor.objects.filter(patient_id=pk)
        patient = get_object_or_404(Patients, pk=pk)


        context = {"all_appointments": all_appointments, "patient": patient, }
        return render(request, "opd/track_appt_doc.html", context)




####################  APPOINTMENT DETAIL (re-schedule / cancel ) FORM (available during pending) ###########
def appointment_details(request, token_number, appt_type):
    if appt_type == 'det_to_doc': # det means detail
        appointment = get_object_or_404(Appointments_To_Doctor, token_number=token_number)
        if appointment:
            doctor = appointment.doctor_and_dpt
            if doctor:
                context = {"appointment": appointment, "doctor": doctor, }
                return render(request, "opd/appt_to_doc_detail.html", context)
        else:
            context = {"appointment": appointment, }
            return render(request, "opd/appt_to_doc_detail.html", context)




##################################### DELETING ALL APPOINTMENTS ############################
@require_POST
def delete_appointment(request, token_number, appt_type):
    if appt_type == 'del_to_doc':
        apt_obj = get_object_or_404(Appointments_To_Doctor, token_number=token_number)
        apt_obj.delete()
        messages.success(request, "Appointment successfully deleted.")
        return redirect('opd:history', 'his_to_doc')



#########################   BOOK ALL APPOINTMENTS #####################



@require_POST
def book_appointment(request, appt_type):
    ## BOOKING TO DOC
    if appt_type == 'boo_to_doc':
        form = Book_appt_TO_DOC_form(request.POST)
        if form.is_valid():


            appointment = form.save()
            weight = form.cleaned_data['weight']
            heart_rate = form.cleaned_data['heart_rate']
            respiratory_rate = form.cleaned_data['respiratory_rate']
            blood_pressure =form.cleaned_data['blood_pressure']
            body_temperature = form.cleaned_data['body_temperature']
            patient_id = form.cleaned_data['patient_id']
            appointment_date = form.cleaned_data['appointment_date']
            patient_name = form.cleaned_data['patient_name']

            token_number = form.cleaned_data['token_number']
            problem = form.cleaned_data['problem']
            doctor_and_dpt = form.cleaned_data['doctor_and_dpt']

            Medical_Record.objects.create(
                patient_name=patient_name,
                token_number=token_number,
                problem=problem,
                doctor_and_dpt=doctor_and_dpt,
                blood_pressure=blood_pressure,
                body_temperature=body_temperature,
                heart_rate=heart_rate,
                respiratory_rate=respiratory_rate,
                weight=weight,
                patient_id=patient_id,
                appointment_date=appointment_date,
            )



            # Update patient status
            p = get_object_or_404(Patients, patient_id=appointment.patient_id)
            p.status = "pending"
            p.save()
            messages.success(request, f"Success!  appointment booked")
            form = search_patient_form()
            context = {"form": form}
            return render(request, "opd/dashboard.html", context)
@require_POST
def send_info(request):
    form = Send_info_and_vitals_to_doc_Form(request.POST)
    if form.is_valid():
        token_number = form.cleaned_data.get('token_number')
        form.save()

        item = get_object_or_404(Send_Info_To_Opd, token_number=token_number)
        item.status = True
        item.save()

        messages.success(request, f"Success!  Patients' info sent.")
        form = search_patient_form()
        context = {"form": form}
        return redirect("opd:opd_dashboard")






######################## OPD DASHBOARD ###################
@login_required
def opd_dashboard(request):

    # Retrieve the search text from the GET parameters
    search_text = request.GET.get("search", "")

    # Create a form instance with the GET parameters
    form = search_patient_form(request.GET)


    # Check if the form is valid
    if form.is_valid() and form.cleaned_data["search"]:
        search = form.cleaned_data["search"]
        search_in = form.cleaned_data.get("name_or_id")

        # Searching with id number
        if search_in == "identification_number":
            persons = Patients.objects.filter(patient_id__icontains=search)
            if persons.exists():
                # Convert queryset to a list
                persons_list = list(persons)
                return render(
                    request,
                    "opd/dashboard.html",
                    {
                        "patients": persons_list,
                        "form": form,
                        "search_text": search_text,

                    },
                )
            else:
                return render(
                    request,
                    "opd/dashboard.html",
                    {"patients": "", "form": form, "search_text": search_text},
                )

        # Searching with name
        if search_in == "name":
            persons: QuerySet[Patients] = Patients.objects.filter(name__icontains=search)
            if persons.exists():
                # Convert queryset to a list
                people_list = list(persons)
                return render(
                    request,
                    "opd/dashboard.html",
                    {"patients": people_list, "form": form, "search_text": search_text}
                )
            else:
                return render(
                    request,
                    "opd/dashboard.html",
                    {"patients": "", "form": form, "search_text": search_text},
                )
        raise PermissionDenied("Invalid search criteria")

    # Handle case where the form is not valid or no search query is provided
    all_info_from_reception = Send_Info_To_Opd.objects.filter(status=False)
    return render(
        request, "opd/dashboard.html", {"form": form, "search_text": search_text, 'all_info_from_reception':all_info_from_reception}
    )

#  this function only displays the form
def receive_info(request):
    all_info_from_reception = Send_Info_To_Opd.objects.filter(status=False)
    context = {"all_info_from_reception": all_info_from_reception}
    return render(request, 'opd/receive_info_fro_rec.html', context)
