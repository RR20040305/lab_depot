from django.urls import path
from . import views

app_name = 'laboratories'

urlpatterns = [
    path('', views.LaboratoryListView.as_view(), name='list'),
    path('create/', views.LaboratoryCreateView.as_view(), name='create'),
    path('<str:lab_id>/edit/', views.LaboratoryUpdateView.as_view(), name='update'),
    path('<str:lab_id>/', views.LaboratoryDetailView.as_view(), name='detail'),
]
