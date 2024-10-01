from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from Patients.forms import Add_patient_form
from Patients.models import Patients
from .forms import search_patient_form
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
import uuid
from django.views.decorators.http import require_POST
from .forms import Book_appt_To_Doc_form, Book_appt_To_Opd_form
from .models import Appointments_To_Opd, Appointments_To_Doc, Send_Info_To_Opd



def generate_uuid():
    return uuid.uuid4()

######################## DELETING ALL APPOINTMENTS ###################
@require_POST
def delete_appointment(request, token_number, appt_type):
    if appt_type == 'del_to_opd':
        apt_obj = get_object_or_404(Appointments_To_Opd, token_number=token_number)
        apt_obj.delete()
        messages.success(request, 'Appointment successfully deleted.')
        return redirect('receptionists:history', 'his_to_opd')

    elif appt_type == 'del_to_doc':
        apt_obj = get_object_or_404(Appointments_To_Doc, token_number=token_number)
        apt_obj.delete()
        messages.success(request, 'Appointment successfully deleted.')
        return redirect('receptionists:history', 'his_to_doc')




#################### TRACK INDIVIDUAL PATIENT APPOINTMENT ###########################
def track_appointment(request, pk, appt_type):
    if appt_type == 'tra_to_opd':
        all_appointments = Appointments_To_Opd.objects.filter(patient_id=pk)
        patient = get_object_or_404(Patients, pk=pk)
        context = {'all_appointments':all_appointments, "patient":patient}
        return render(request, 'receptionists/track_appt_opd.html', context)
    elif appt_type == 'tra_to_doc':
        all_appointments = Appointments_To_Doc.objects.filter(patient_id=pk)
        patient = get_object_or_404(Patients, pk=pk)
        context = {'all_appointments':all_appointments, "patient":patient}
        return render(request, 'receptionists/track_appt_doc.html', context)


##################### BOOKING APPOINTMENTS ###################
@require_POST
def book_appointment(request, appt_type):
    # BOOKING TO OPD
    if appt_type == 'boo_to_opd':
        form = Book_appt_To_Opd_form(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)

            appointment.save()

            messages.success(request, f"Success! Appointment booked")
            return redirect('receptionists:receptionists_dashboard')

    elif appt_type == 'boo_to_doc':
        form = Book_appt_To_Doc_form(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.save()
            messages.success(request, f"Success! Appointment booked")
            return redirect('receptionists:receptionists_dashboard')




######################################### RESCHEDULE APPOINTMENT ####################
def edit_appointment(request, token_number, appt_type):

    # EDIT AN APPOINTMENT WITH OPD
    if appt_type == 'edi_to_opd':
        appointment_to_edit = get_object_or_404(Appointments_To_Opd, token_number=token_number)
        if request.method == 'POST':

            form = Book_appt_To_Opd_form(request.POST, instance=appointment_to_edit)
            if form.is_valid():
                updated_appointment = form.save()
                messages.success(request, f"Appointment updated successfully")
                return redirect('receptionists:appointment_details', token_number=updated_appointment.token_number, appt_type ='det_to_opd')

    ########## show reschedule form to make changes #############
    #### if you click on reschedule, it comes  ( the template that contains cancel and reschedule )

        else:
            form = Book_appt_To_Opd_form(instance=appointment_to_edit)

            return render(request, 'receptionists/resc_appt_opd.html', {"form":form, "appointment_to_edit":appointment_to_edit})
    # EDIT AN APPOINTMENT WITH A DOCTOR
    elif appt_type == 'edi_to_doc':
        appointment_to_edit = get_object_or_404(Appointments_To_Doc, token_number=token_number)
        if request.method == 'POST':

            form = Book_appt_To_Doc_form(request.POST, instance=appointment_to_edit)
            if form.is_valid():
                updated_appointment = form.save()
                messages.success(request, f"Appointment updated successfully")
                return redirect('receptionists:appointment_details', token_number=updated_appointment.token_number, appt_type ='det_to_doc')

    ########## show reschedule form to make changes #############
    #### if you click on reschedule, it comes  ( the template that contains cancel and reschedule )

        else:
            form = Book_appt_To_Doc_form(instance=appointment_to_edit)

            return render(request, 'receptionists/resc_appt_doc.html', {"form":form, "appointment_to_edit":appointment_to_edit})




##########################    ALL APPOINTMENT HISTORY (unit to unit) ####################
def history(request, appt_type):

    #   APPOINTMENTS HISTORY FROM receptionists TO DOCTOR
    if appt_type == 'his_to_doc':
        all_appts_to_docs = Appointments_To_Doc.objects.all().order_by('-created')

        paginator = Paginator(all_appts_to_docs, 10)
        page_number = request.GET.get('page', 1)
        posts = paginator.page(page_number)

        context = {"all_appts_to_docs": all_appts_to_docs, "posts": posts}
        # Pass the queryset to the template
        return render(request, 'receptionists/appt_his_for_doc.html', context)

    #  APPOINTMENT HISTORY FROM receptionists TO OPD
    elif appt_type == 'his_to_opd':
        all_appts_to_opd = Appointments_To_Opd.objects.all().order_by('-created')  # Get all appointments
        paginator = Paginator(all_appts_to_opd, 10)
        page_number = request.GET.get('page', 1)
        posts = paginator.page(page_number)

        context = {"all_appts_to_opd": all_appts_to_opd, 'posts': posts}
        return render(request, 'receptionists/appt_his_for_opd.html', context)



#############################  DISPLAY ALL APPOINTMENT FORMS #######################
def display_form(request, patient_id, appt_type):

    # display rec_opd appointment form
    if appt_type == 'dis_to_opd':
        form = Book_appt_To_Opd_form()
        patient = get_object_or_404(Patients, pk=patient_id)
        if patient:
            id_number = patient.patient_id
            name = patient.name
            token = generate_uuid()
            context = {'form': form, 'token': token, 'name':name, 'id_number': id_number}
            return render(request, 'receptionists/appt_form_opd.html', context)
        return HttpResponse("No patient found")

    # display rec_doc appointment form
    elif appt_type == 'dis_to_doc':
        form = Book_appt_To_Doc_form()
        patient = get_object_or_404(Patients, pk=patient_id)
        if patient:
            id_number = patient.patient_id
            name = patient.name
            token = generate_uuid()
            context = {'form': form, 'token': token, 'name': name, 'id_number': id_number}
            return render(request, 'receptionists/appt_form_doc.html', context)
        return HttpResponse("No patient found")




def generate_card(request, pk):
    patient = get_object_or_404(Patients, pk=pk)
    # Render the HTML template with context data
    context = {'patient': patient}
    html_string = render_to_string('receptionists/card_template.html', context )
    # Generate the PDF
    html = HTML(string=html_string)
    pdf = html.write_pdf()
    # Create a response object with the PDF
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="patient_{pk}_card.pdf"'
    return response


def edit_patient(request, pk):
    patient_to_edit = get_object_or_404(Patients, pk=pk)
    if request.method == 'POST':
        form: Add_patient_form = Add_patient_form(request.POST, instance=patient_to_edit )
        if form.is_valid():
            updated_patient = form.save()
            messages.success(request, f"{patient_to_edit}'s info updated successfully ")
            return redirect('receptionists:patient_detail_view', pk=updated_patient.pk)
    else:
        form = Add_patient_form(instance=patient_to_edit)
    context = {'form': form}
    return render(request, 'receptionists/edit_patient.html',context )


def patient_detail_view(request, pk):
    patient = get_object_or_404(Patients, pk=pk)
    if patient:
        patient_detail = Patients.objects.get(pk=pk)
        context = {"patient_detail": patient_detail}
        return render(request, "receptionists/patient_detail.html", context)
    else:
        return HttpResponse("Patient Not Found")


@login_required
def add_patient(request):
    if request.method == "POST":
        form = Add_patient_form(request.POST)
        if form.is_valid():
            patient = form.save()
            messages.success(request, f"{patient.name.title()}'s Data Added")
            return redirect('receptionists:patient_detail_view', pk=patient.patient_id)
    else:
        form = Add_patient_form()
    context = {"form": form}
    return render(request, "receptionists/add_patient.html", context )


def all_patients(request):
    total_patients = Patients.objects.all()
    paginator_first_10 = Paginator(total_patients, 10)
    page = request.GET.get("page")
    paged_patients = paginator_first_10.get_page(page)
    number_of_patients = total_patients.count()
    context = {"number_of_patients": number_of_patients,"total_patients": paged_patients,}
    return render(request,"receptionists/all_patients.html", context)


# Create your views here.
@login_required
def receptionists_dashboard(request):
    # Retrieve the search text from the GET parameters
    search_text = request.GET.get("search", "")
    # Create a form instance with the GET parameters
    form = search_patient_form(request.GET)
    # people = set()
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
                context = { "patients": persons_list,"form": form,"search_text": search_text,}
                return render(request,"receptionists/dashboard.html", context)
            else:
                form = search_patient_form()
                context = {"patients": "", "form": form, "search_text": search_text}
                return render(request,"receptionists/dashboard.html",context)

        # Searching with name
        if search_in == "name":
            persons = Patients.objects.filter(name__icontains=search)
            if persons.exists():
                # Convert queryset to a list
                people_list = list(persons)
                context = {"patients": people_list, "form": form, "search_text": search_text}
                return render(request,"receptionists/dashboard.html", context)
            else:
                context = {"patients": "", "form": form, "search_text": search_text}
                return render(request,"receptionists/dashboard.html", context)
        raise PermissionDenied("Invalid search criteria")
    # Handle case where the form is not valid or no search query is provided

    total_patients = Patients.objects.all()
    context = {"form": form, "search_text": search_text, 'total_patients':total_patients }
    return render(request, "receptionists/dashboard.html", context)

################## APPOINTMENT DETAIL (has the rescheduling and cancel option ) #####################
def appointment_details(request, token_number, appt_type):
    if appt_type == 'det_to_opd':
        appointment = get_object_or_404(Appointments_To_Opd, token_number=token_number)
        if appointment:
            opd_person = appointment.opd_person
            context = {"opd_person":opd_person, "appointment": appointment}
            return render(request, 'receptionists/appt_to_opd_detail.html', context)

    elif appt_type == 'det_to_doc':
        appointment = get_object_or_404(Appointments_To_Doc, token_number=token_number)
        if appointment:
            doc_person = appointment.doc_person

            context = {"doc_person":doc_person, "appointment": appointment}
            return render(request, 'receptionists/appt_to_doc_detail.html', context)


def send_info_to_opd(request, pk):
    patient = get_object_or_404(Patients, pk=pk)

    Send_Info_To_Opd.objects.create(
        patient=patient,
        mode_of_payment=patient.mode_of_payment,
        patient_id = patient.patient_id,
        phone =patient.phone,
        token_number=generate_uuid()




    )
    messages.success(request, f"Success! Appointment booked")
    return redirect('receptionists:receptionists_dashboard')

