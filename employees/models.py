from django.conf import settings
from django.db import models
from laboratories.models import Laboratory

class Employee(models.Model):
    emp_id = models.CharField(max_length=20, primary_key=True, verbose_name="Табельный номер")
    fio = models.CharField(max_length=150, verbose_name="ФИО", help_text="Фамилия Имя Отчество")
    position = models.CharField(max_length=100, verbose_name="Должность")
    lab = models.ForeignKey(Laboratory, on_delete=models.PROTECT, related_name="employees", verbose_name="Лаборатория")
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="employee_profile",
        verbose_name="Учётная запись",
        help_text="Связанный аккаунт для входа",
    )

    def __str__(self):
        return f"{self.fio} ({self.position})"

    class Meta:
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"
        ordering = ["fio"]
