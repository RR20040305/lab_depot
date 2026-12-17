from django.urls import path
from . import views

app_name = 'employees'

urlpatterns = [
    path('', views.EmployeeListView.as_view(), name='list'),
    path('create/', views.EmployeeCreateView.as_view(), name='create'),
    path('<str:emp_id>/edit/', views.EmployeeUpdateView.as_view(), name='update'),
    path('<str:emp_id>/', views.EmployeeDetailView.as_view(), name='detail'),
]
