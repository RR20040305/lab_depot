from django import forms
from django.utils import timezone
from .models import Issue
from equipment.models import Equipment

class IssueFilterForm(forms.Form):
    equipment = forms.ModelChoiceField(
        queryset=Equipment.objects.order_by("name"),
        required=False,
        label="Оборудование",
        empty_label="Всё оборудование"
    )
    # Поле employee УДАЛЕНО, так как юзер видит только свои выдачи
    
    status = forms.ChoiceField(
        required=False,
        label="Статус",
        choices=[("", "Все статусы")] + list(Issue.Status.choices)
    )

class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ["equipment", "employee", "return_date"]
        labels = {
            "equipment": "Оборудование",
            "employee": "Сотрудник",
            "return_date": "Планируемая дата возврата",
        }
        help_texts = {
            "return_date": "Укажите дату, когда сотрудник обязуется вернуть оборудование.",
        }
        widgets = {
            "return_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

    def clean_return_date(self):
        return_date = self.cleaned_data["return_date"]
        if return_date < timezone.localdate():
            raise forms.ValidationError("Нельзя оформить выдачу на прошедшую дату.")
        return return_date
