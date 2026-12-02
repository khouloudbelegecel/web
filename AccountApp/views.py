from django.shortcuts import render
from django.http import HttpResponse
from django.http import Http404
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .models import Specialty


# Create your views here.
def home(req, name):
    return HttpResponse(f"hello {name}")


def listSpecialties(req):
    liste = Specialty.objects.all()
    return render(req, "liste.html", {"Specialties": liste})


class ListSpecialtiesView(ListView):
    model = Specialty
    template_name = "account/liste.html"
    context_object_name = "specialities"

class addSpecialtyView(CreateView):
    model = Specialty
    template_name = "account/form.html"
    fields = ("name",)
    success_url = reverse_lazy("listSpecialtiesView")

def detailSpecialty(req, id):
    try:
        specialty = Specialty.objects.get(pk=id)
        liste = specialty.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("Specialty does not exist")
    return render(req, "account/detailspecialty.html", {"spec": specialty, "liste": liste})