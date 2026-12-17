from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from employees.models import Employee

class EmployeeInline(admin.StackedInline):
    model = Employee
    can_delete = False
    verbose_name_plural = 'Профиль сотрудника'
    fk_name = 'user'

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("id", "username", "email", "is_staff", "is_active")
    search_fields = ("username", "email")
    ordering = ("username",)
    inlines = (EmployeeInline,)
