from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Organization
from .forms import OrganizationForm

class HomePageView(ListView):
    model = Organization
    template_name = "home.html"
    context_object_name = "home"

class OrganizationCreateView(CreateView):
    model = Organization
    form_class = OrganizationForm
    template_name = "organization_form.html"
    success_url = reverse_lazy('home')
