from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from config.utils import DataMixin
from .models import Employee
from .forms import EmployeeForm

class EmployeeListView(DataMixin, ListView):
    model = Employee
    template_name = 'employees/employee_list.html'
    context_object_name = 'employees_list'
    title_page = "Список сотрудников"

class EmployeeDetailView(DataMixin, DetailView):
    model = Employee
    template_name = 'employees/employee_detail.html'
    context_object_name = 'employee'
    pk_url_kwarg = 'emp_id'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return self.get_mixin_context(context, title=f"Сотрудник: {self.object.fio}")

class EmployeeCreateView(LoginRequiredMixin, PermissionRequiredMixin, DataMixin, CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'employees/employee_form.html'
    success_url = reverse_lazy('employees:list')
    title_page = "Добавление сотрудника"
    permission_required = 'employees.add_employee'
    raise_exception = True

class EmployeeUpdateView(LoginRequiredMixin, PermissionRequiredMixin, DataMixin, UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'employees/employee_form.html'
    success_url = reverse_lazy('employees:list')
    title_page = "Редактирование сотрудника"
    pk_url_kwarg = 'emp_id'
    permission_required = 'employees.change_employee'
    raise_exception = True
