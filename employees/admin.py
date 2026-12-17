from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("emp_id", "fio", "position", "lab", "user")
    search_fields = ("emp_id", "fio")
    list_filter = ("lab",)
    raw_id_fields = ("user",)
