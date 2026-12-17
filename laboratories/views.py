from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from config.utils import DataMixin
from .models import Laboratory
from .forms import LaboratoryForm

class LaboratoryListView(DataMixin, ListView):
    model = Laboratory
    template_name = 'laboratories/laboratory_list.html'
    context_object_name = 'laboratories_list'
    title_page = "Список лабораторий"

class LaboratoryDetailView(DataMixin, DetailView):
    model = Laboratory
    template_name = 'laboratories/laboratory_detail.html'
    context_object_name = 'laboratory'
    pk_url_kwarg = 'lab_id'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return self.get_mixin_context(context, title=f"Лаборатория {self.object.lab_id}")

class LaboratoryCreateView(DataMixin, CreateView):
    model = Laboratory
    form_class = LaboratoryForm
    template_name = 'laboratories/laboratory_form.html'
    success_url = reverse_lazy('laboratories:list')
    title_page = "Добавление лаборатории"

class LaboratoryUpdateView(DataMixin, UpdateView):
    model = Laboratory
    form_class = LaboratoryForm
    template_name = 'laboratories/laboratory_form.html'
    success_url = reverse_lazy('laboratories:list')
    title_page = "Редактирование лаборатории"
    pk_url_kwarg = 'lab_id'
