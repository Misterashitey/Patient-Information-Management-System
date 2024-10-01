from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.views.decorators.http import require_POST

from Patients.models import Patients, Medical_Record
from Receptionists.forms import search_patient_form
from Opd.models import Appointments_To_Doctor, Send_info_and_vitals_to_doc
from django.db.models import QuerySet
from Patients.forms import Diagnoses_observations_medication_form
from Receptionists.models import Appointments_To_Doc
from Doctors.models import Drugs_To_Pharmacy
from Doctors.forms import Drugs_To_Pharmacy_Form

# Create your views here.


@login_required
def doctors_dashboard(request):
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
                    "doctors/doctor_dashboard.html",
                    {
                        "patients": persons_list,
                        "form": form,
                        "search_text": search_text,

                    },
                )
            else:
                return render(
                    request,
                    "doctors/doctor_dashboard.html",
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
                    "doctors/doctor_dashboard.html",
                    {"patients": people_list, "form": form, "search_text": search_text}
                )
            else:
                return render(
                    request,
                    "doctors/doctor_dashboard.html",
                    {"patients": "", "form": form, "search_text": search_text},
                )
        raise PermissionDenied("Invalid search criteria")

    # Handle case where the form is not valid or no search query is provided
    all_info_from_opd = Send_info_and_vitals_to_doc.objects.filter(status=False)
    return render(
        request, "doctors/doctor_dashboard.html", {"form": form, "search_text": search_text, 'all_info_from_opd':all_info_from_opd}
    )



def fetch_appointments(request, appt_type):
    if appt_type == "fet_fro_opd":
        all_appointments = Appointments_To_Doctor.objects.filter(doctor_and_dpt__doctor_user=request.user, status=False)
        context = {'all_appointments': all_appointments}
        return render(request, 'doctors/appts_fro_opd.html', context)
    elif appt_type == 'fet_fro_rec':
        all_appointments = Appointments_To_Doc.objects.filter(doc_person__doctor_user=request.user, status=False)
        context = {'all_appointments': all_appointments}
        return render(request, 'doctors/appts_fro_rec.html', context)



# the detail of an individual patient's appt/notification
def fetch_single_note_detail(request, note_type, token_number):
    if note_type == "not_fro_opd":
        if request.method == 'POST':
            form = Diagnoses_observations_medication_form(request.POST)
            if form.is_valid():
                Medical_Record.objects.filter(token_number=token_number).update(
                    diagnose=form.cleaned_data["diagnose"],
                    observation=form.cleaned_data["observation"],
                    drug = form.cleaned_data['drug'],
                    status = True

            )
                # Create a new Drugs_To_Pharmacy instance
                Drugs_To_Pharmacy.objects.create(
                    patient_name = form.cleaned_data['patient_name'],
                    diagnose=form.cleaned_data["diagnose"],
                    observation=form.cleaned_data["observation"],
                    token_number=token_number,  # token_number comes from the context or form
                    drug=form.cleaned_data['drug'],
                    status=False,  # Assuming status should be set to True, adjust if needed
                    pharmacy_user=form.cleaned_data["pharmacy_user"],  # Ensure this is passed in the form
                )


                appt = get_object_or_404(Appointments_To_Doctor, token_number=token_number)
                appt.status = True
                appt.save()
                messages.success(request, 'Patient re-directed to the pharmacy ')
                return redirect('doctors:doctors_dashboard')

        else:
            form = Diagnoses_observations_medication_form()
            notification = get_object_or_404(Appointments_To_Doctor, token_number=token_number)
            context = {'notification': notification, 'form': form}
            return render(request, 'doctors/not_fro_opd_detail.html', context)


def access_medical_records(request, patient_id):
    all_med_records = Medical_Record.objects.filter(patient_id=patient_id)
    context = {'all_med_records': all_med_records}
    return render(request, 'doctors/med_rec_list.html', context)


def medical_record_detail(request, token_number):
    detailed_med_record = Medical_Record.objects.get(token_number=token_number)
    context = {'detailed_med_record': detailed_med_record}
    return render(request, 'doctors/med_rec_detail.html', context)


def click_to_complete(request, token_number,  appt_type, ):
    if appt_type == 'fet_fro_rec':
        appt_to_complete = get_object_or_404(Appointments_To_Doc, token_number=token_number)
        appt_to_complete.status = True
        appt_to_complete.save()
        messages.success(request, 'Successfully completed the Appointment')
        return redirect('doctors:fetch_appointments', appt_type= appt_type)


def receive_info(request):
    all_info_from_opd = Send_info_and_vitals_to_doc.objects.filter(status=False)
    context = {"all_info_from_opd": all_info_from_opd}
    return render(request, 'doctors/receive_info_fro_opd.html', context)

from Doctors.forms import Drugs_To_Pharmacy_Form

def display_form_to_send_to_pharmacy(request, token_number, pk):
    form = Drugs_To_Pharmacy_Form()
    patient_vitals_object = Send_info_and_vitals_to_doc.objects.get(token_number=token_number)

    patient = get_object_or_404(Patients, pk=pk)
    token = token_number
    context = {'form':form, 'patient_vitals_object':patient_vitals_object, 'token': token, 'patient': patient,}
    return render(request, 'opd/send_info_parmacy.html', context)


@require_POST
def send_info(request):
    form = Drugs_To_Pharmacy_Form(request.POST)
    if form.is_valid():
        token_number = form.cleaned_data.get('token_number')
        form.save()

        item = get_object_or_404(Send_info_and_vitals_to_doc, token_number=token_number)
        item.status = True
        item.save()

        messages.success(request, f"Success!  Patients' info sent.")

        return redirect("doctors:doctors_dashboard")