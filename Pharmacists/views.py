
from django.shortcuts import render
from django.core.exceptions import PermissionDenied
from Receptionists.forms import search_patient_form
from django.contrib.auth.decorators import login_required
from django.db.models import QuerySet
from Patients.models import Patients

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


    return render(
        request, "pharmacists/pharmacists_dashboard.html", {"form": form, "search_text": search_text}
    )


