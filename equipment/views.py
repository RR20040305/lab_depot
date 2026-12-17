from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.db.models import Q, Count
from django.shortcuts import render
from config.utils import DataMixin
from .models import Equipment
from .forms import EquipmentForm
from issues.models import Issue

# 1. Список оборудования (ListView)
class EquipmentListView(DataMixin, ListView):
    model = Equipment
    template_name = 'equipment/equipment_list.html'
    context_object_name = 'equipment_list'
    title_page = "Список оборудования"
    paginate_by = 5

    def get_queryset(self):
        query = self.request.GET.get("q", "").strip()
        qs = Equipment.objects.all()
        if query:
            qs = qs.filter(Q(name__icontains=query) | Q(inv_num__icontains=query))
        return qs.annotate(issue_count=Count('issues'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get("q", "").strip()
        return context


# 2. Детали оборудования (DetailView)
class EquipmentDetailView(DataMixin, DetailView):
    model = Equipment
    template_name = 'equipment/equipment_detail.html'
    context_object_name = 'equipment'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        eq = self.object
        # Ищем активную выдачу для этого оборудования
        busy_info = Issue.objects.filter(equipment=eq, status=Issue.Status.ACTIVE).select_related('employee').first()
        return self.get_mixin_context(context, title=f"Оборудование: {eq.name}", busy_info=busy_info)


# 3. Создание оборудования (CreateView)
class EquipmentCreateView(DataMixin, CreateView):
    model = Equipment
    form_class = EquipmentForm
    template_name = 'equipment/equipment_form.html'
    success_url = reverse_lazy('equipment:list')
    title_page = "Добавление оборудования"


# 4. Редактирование оборудования (UpdateView)
class EquipmentUpdateView(DataMixin, UpdateView):
    model = Equipment
    form_class = EquipmentForm
    template_name = 'equipment/equipment_form.html'
    success_url = reverse_lazy('equipment:list')
    title_page = "Редактирование оборудования"
    slug_url_kwarg = 'slug'


# 5. Поиск свободного оборудования (Функциональное представление)
def available_equipment(request):
    status_filter = request.GET.get('status', 'исправно')
    available_list = Equipment.objects.filter(status=status_filter).exclude(issues__status=Issue.Status.ACTIVE).order_by('name')
    return render(request, 'equipment/available.html', {
        'available_list': available_list,
        'status_filter': status_filter,
    })
