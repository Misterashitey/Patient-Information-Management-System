
from django.http import HttpResponse
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.shortcuts import render, redirect
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.debug import sensitive_post_parameters
from Pharmacists.models import Pharmacists
from Receptionists.models import Receptionists
from Doctors.models import Doctors
from Opd.models import Opd

# IMPORTING MODELS

from django.contrib.auth import authenticate, login
from .forms import Login_form

UserModel = get_user_model()
# Create your views here.

# DISPLAY LOGIN PAGE
def display_login_page(request):
    form = Login_form()
    context = {'form': form}
    return render(request, 'registration/login.html', context)



@sensitive_post_parameters()
@csrf_protect
@never_cache
def login_view(request):
    next_url = request.GET.get('next', '')
    if request.method == "POST":
        form: Login_form = Login_form(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            staff_department = request.POST["staff_department"]
            user_ID = request.POST['user_ID']
            user = authenticate(
                request,
                user_ID=cd['user_ID'],
                password=cd['password']
            )

            if user is not None:
                if user.is_active:
                    login(request, user)

                    # FOR DOCTORS
                    if staff_department == "Doctors":
                        doctor = Doctors.objects.filter(doctor_user__user_ID__icontains=user_ID)
                        if doctor:
                            return redirect(next_url or "doctors:doctors_dashboard")
                        else:
                            messages.error(request, "please select appropriate department")
                            return redirect('core:display_login_page')

                    # for Pharmacists
                    if staff_department == "Pharmacists":
                        pharma = Pharmacists.objects.filter(pharmacist_user__user_ID__icontains=user_ID)
                        if pharma:
                            return redirect(next_url or "pharmacists:pharmacists_dashboard")
                        else:
                            messages.error(request, "please select appropriate department")
                            return redirect('core:display_login_page')






                   #  FOR RECORDS
                    if staff_department == "Receptionists":
                        rec = Receptionists.objects.filter(receptionists_user__user_ID__icontains=user_ID)
                        if rec:
                            return redirect(next_url or "receptionists:receptionists_dashboard")
                        else:
                            messages.error(request, "please select appropriate department")
                            return redirect('core:display_login_page')



                    # FOR OPD
                    if staff_department == 'OPD':
                        opd_person = Opd.objects.filter(opd_user__user_ID__icontains=user_ID)
                        if opd_person:
                            return redirect(next_url or "opd:opd_dashboard")
                        else:
                            messages.error(request, "please select appropriate department")
                            return redirect('core:display_login_page')

                else:
                    return HttpResponse('Disabled Account')
            else:
                messages.error(request, "User ID and Password do not match")
                return redirect ('core:display_login_page')
                   # return HttpResponse('Invalid login')
    else:
        form = Login_form()

    return render(
        request, "registration/login.html", {"form": form}
    )
