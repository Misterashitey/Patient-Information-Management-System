from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def doctors_dashboard(request):
    return HttpResponse("<h1>Doctors Dashboard</h1>")