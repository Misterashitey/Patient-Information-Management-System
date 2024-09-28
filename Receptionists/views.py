from django.contrib.auth.decorators import login_required
from Patients.models import Patients
from django.core.exceptions import PermissionDenied
from Receptionists.froms import search_patient_form
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse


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
                context = {"patients": persons_list, "form": form, "search_text": search_text, }
                return render(request, "receptionists/dashboard.html", context)
            else:
                form = search_patient_form()
                context = {"patients": "", "form": form, "search_text": search_text}
                return render(request, "receptionists/dashboard.html", context)

        # Searching with name
        if search_in == "name":
            persons = Patients.objects.filter(name__icontains=search)
            if persons.exists():
                # Convert queryset to a list
                people_list = list(persons)
                context = {"patients": people_list, "form": form, "search_text": search_text}
                return render(request, "receptionists/dashboard.html", context)
            else:
                context = {"patients": "", "form": form, "search_text": search_text}
                return render(request, "receptionists/dashboard.html", context)
        raise PermissionDenied("Invalid search criteria")
    # Handle case where the form is not valid or no search query is provided
    context = {"form": form, "search_text": search_text}
    return render(request, "receptionists/dashboard.html", context)


def patient_detail_view(request, pk):
    patient = get_object_or_404(Patients, pk=pk)
    if patient:
        patient_detail = Patients.objects.get(pk=pk)
        context = {"patient_detail": patient_detail}
        return render(request, "receptionists/patient_detail.html", context)
    else:
        return HttpResponse("Patient Not Found")