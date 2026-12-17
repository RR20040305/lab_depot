from django.urls import path
from . import views

app_name = 'issues'

urlpatterns = [
    path('', views.IssueListView.as_view(), name='list'),
    path('create/', views.IssueCreateView.as_view(), name='create'),
    path('<int:issue_id>/edit/', views.IssueUpdateView.as_view(), name='update'),
    path('<int:issue_id>/cancel/', views.IssueCancelView.as_view(), name='cancel'),
    path('<int:issue_id>/', views.IssueDetailView.as_view(), name='detail'),
]
