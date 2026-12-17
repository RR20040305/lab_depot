from django import forms
from .models import Equipment

class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ["inv_num", "name", "status", "image"]
        labels = {
            "inv_num": "Инвентарный номер",
            "name": "Название",
            "status": "Состояние",
            "image": "Фотография (необязательно)",
        }
