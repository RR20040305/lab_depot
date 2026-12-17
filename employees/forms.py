from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ["emp_id", "fio", "position", "lab"]
        labels = {
            "emp_id": "Табельный номер",
            "fio": "ФИО",
            "position": "Должность",
            "lab": "Лаборатория",
        }
