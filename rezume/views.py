from django.shortcuts import render
from .models import Rezume
from django.urls import reverse_lazy
from .forms import RezumeForm
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    TemplateView,
)

class HomeView(TemplateView):
    template_name = "home.html"

class RezumeListView(ListView):
    model = Rezume
    template_name = "rezume.html"
    context_object_name = "rezumes"
    ordering = ["-id"]

class RezumeDetailView(DetailView):
    model = Rezume
    template_name = "rezume_detail.html"
    context_object_name = "rezume"


class RezumeCreateView(CreateView):
    model = Rezume
    form_class = RezumeForm
    template_name = "rezume_create.html"
    success_url = reverse_lazy("rezume_list")


class RezumeUpdateView(UpdateView):
    model = Rezume
    form_class = RezumeForm
    template_name = "rezume_update.html"
    success_url = reverse_lazy("rezume_list")

class RezumeDeleteView(DeleteView):
    model = Rezume
    template_name = "rezume_confirm_delete.html"
    success_url = reverse_lazy("rezume_list")
