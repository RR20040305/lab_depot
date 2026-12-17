from django.urls import path
from . import views

app_name = 'equipment'

urlpatterns = [
    path('', views.EquipmentListView.as_view(), name='list'),
    path('create/', views.EquipmentCreateView.as_view(), name='create'),
    path('available/', views.available_equipment, name='available'),
    path('<slug:slug>/edit/', views.EquipmentUpdateView.as_view(), name='update'),
    path('<slug:slug>/', views.EquipmentDetailView.as_view(), name='detail'),
]
