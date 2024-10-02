from django.core.exceptions import PermissionDenied
from Receptionists.forms import search_patient_form
from django.contrib.auth.decorators import login_required
from django.db.models import QuerySet
from Patients.models import Patients
from Doctors.models import Drugs_To_Pharmacy
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
@login_required
def pharmacists_dashboard(request):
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
                    "pharmacists/pharmacists_dashboard.html",
                    {
                        "patients": persons_list,
                        "form": form,
                        "search_text": search_text,

                    },
                )
            else:
                return render(
                    request,
                    "pharmacists/pharmacists_dashboard.html",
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
                    "pharmacists/pharmacists_dashboard.html",
                    {"patients": people_list, "form": form, "search_text": search_text}
                )
            else:
                return render(
                    request,
                    "pharmacists/pharmacists_dashboard.html",
                    {"patients": "", "form": form, "search_text": search_text},
                )
        raise PermissionDenied("Invalid search criteria")

    all_info_from_doc = Drugs_To_Pharmacy.objects.filter(status=False)
    return render(
        request, "pharmacists/pharmacists_dashboard.html", {"all_info_from_doc":all_info_from_doc, "form": form, "search_text": search_text}
    )


def fetch_appointments(request, appt_type):
    if appt_type == "fet_fro_doc":
        all_appointments = Drugs_To_Pharmacy.objects.filter(pharmacy_user__pharmacist_user=request.user, status=False)
        context = {'all_appointments': all_appointments}
        return render(request, 'pharmacists/appts_fro_doc.html', context)


def click_to_complete(request, token_number,  appt_type, ):
    if appt_type == 'fet_fro_doc':
        appt_to_complete = get_object_or_404(Drugs_To_Pharmacy, token_number=token_number)
        appt_to_complete.status = True
        appt_to_complete.save()
        messages.success(request, 'Successfully completed the Appointment')
        return redirect('pharmacists:pharmacists_dashboard')


def receive_info(request):
    all_info_from_doc = Drugs_To_Pharmacy.objects.filter(status=False)
    context = {"all_info_from_doc": all_info_from_doc}
    return render(request, 'pharmacists/receive_info_fro_doc.html', context)


def drug_list(request):

    return render(request, 'pharmacists/drug_list.html')