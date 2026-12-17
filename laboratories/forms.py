from django import forms
from .models import Laboratory

class LaboratoryForm(forms.ModelForm):
    class Meta:
        model = Laboratory
        fields = ["lab_id", "responsible", "location"]
        labels = {
            "lab_id": "Номер лаборатории",
            "responsible": "Ответственное лицо",
            "location": "Расположение",
        }
