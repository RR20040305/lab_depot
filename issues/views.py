from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.views.generic import ListView, DetailView, CreateView, UpdateView, View
from django.urls import reverse_lazy
from django.shortcuts import redirect, get_object_or_404

from config.utils import DataMixin
from .models import Issue
from .forms import IssueForm, IssueFilterForm

def _get_employee(user):
    return getattr(user, 'employee_profile', None)

class IssueListView(LoginRequiredMixin, DataMixin, ListView):
    model = Issue
    template_name = 'issues/issue_list.html'
    context_object_name = 'issues_list'
    title_page = "Список выдач"
    extra_context = {"page_description": "Просмотр и фильтрация активных выдач."}

    def get_queryset(self):
        # Если есть право видеть все - показываем все, иначе только свои
        if self.request.user.has_perm('issues.view_all_issues'):
            qs = Issue.objects.select_related('equipment', 'employee', 'employee__user')
        else:
            qs = Issue.objects.filter(employee__user=self.request.user).select_related('equipment', 'employee')

        self.filter_form = IssueFilterForm(self.request.GET or None)
        if self.filter_form.is_bound and self.filter_form.is_valid():
            cd = self.filter_form.cleaned_data
            if cd.get("equipment"): qs = qs.filter(equipment=cd["equipment"])
            if cd.get("status"):    qs = qs.filter(status=cd["status"])
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_issues'] = self.get_queryset().count()
        context['form'] = self.filter_form
        return context


class IssueDetailView(LoginRequiredMixin, DataMixin, DetailView):
    model = Issue
    template_name = 'issues/issue_detail.html'
    context_object_name = 'issue'
    pk_url_kwarg = 'issue_id'

    def get_queryset(self):
        if self.request.user.has_perm('issues.view_all_issues'):
            return Issue.objects.select_related('equipment', 'employee')
        return Issue.objects.filter(employee__user=self.request.user).select_related('equipment', 'employee')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        eq = self.object.equipment
        busy_info = Issue.objects.filter(equipment=eq, status=Issue.Status.ACTIVE).select_related('employee').first()
        return self.get_mixin_context(context, title=f"Выдача №{self.object.pk}", busy_info=busy_info)


class IssueCreateView(LoginRequiredMixin, DataMixin, CreateView):
    model = Issue
    form_class = IssueForm
    template_name = 'issues/issue_form.html'
    success_url = reverse_lazy('issues:list')
    title_page = "Создание выдачи"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Если нет права управлять чужими - скрываем выбор других сотрудников
        if not self.request.user.has_perm('issues.manage_any_issue'):
            employee = _get_employee(self.request.user)
            if employee:
                form.fields['employee'].queryset = form.fields['employee'].queryset.filter(pk=employee.pk)
                form.fields['employee'].initial = employee
        return form

    def form_valid(self, form):
        # Автоназначение владельца на сервере
        if not self.request.user.has_perm('issues.manage_any_issue'):
            employee = _get_employee(self.request.user)
            if employee is None:
                form.add_error(None, 'К вашей учётной записи не привязан профиль сотрудника.')
                return self.form_invalid(form)
            form.instance.employee = employee

        # Бизнес-логика
        equipment = form.cleaned_data['equipment']
        if Issue.objects.filter(equipment=equipment, status=Issue.Status.ACTIVE).exists():
            form.add_error('equipment', 'Это оборудование уже выдано сотруднику.')
            return self.form_invalid(form)
        return super().form_valid(form)


class IssueUpdateView(LoginRequiredMixin, DataMixin, UpdateView):
    model = Issue
    form_class = IssueForm
    template_name = 'issues/issue_form.html'
    success_url = reverse_lazy('issues:list')
    title_page = "Редактирование выдачи"
    pk_url_kwarg = 'issue_id'

    def get_queryset(self):
        if self.request.user.has_perm('issues.manage_any_issue'):
            return Issue.objects.all()
        return Issue.objects.filter(employee__user=self.request.user)

    def form_valid(self, form):
        equipment = form.cleaned_data['equipment']
        if Issue.objects.filter(equipment=equipment, status=Issue.Status.ACTIVE).exclude(pk=self.object.pk).exists():
            form.add_error('equipment', 'Оборудование занято другим сотрудником.')
            return self.form_invalid(form)
        return super().form_valid(form)


class IssueCancelView(LoginRequiredMixin, View):
    def post(self, request, issue_id):
        issue = get_object_or_404(Issue.objects.filter(status=Issue.Status.ACTIVE), pk=issue_id)
        
        # Проверка прав
        if not request.user.has_perm('issues.cancel_issue') and issue.employee.user != request.user:
            raise PermissionDenied("Вы не можете отменять чужую выдачу.")
            
        issue.status = Issue.Status.CANCELLED
        issue.save(update_fields=['status'])
        return redirect('issues:list')
