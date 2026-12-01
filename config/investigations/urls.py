from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("cases/", views.cases_list, name="cases"),
    path("investigators/", views.investigators_list, name="investigators"),
    path("cases/create/", views.create_case, name="create_case"),
    path("cases/<int:case_id>/edit/", views.edit_case, name="edit_case"),
    path("cases/<int:case_id>/delete/", views.delete_case, name="delete_case"),
    path("evidence/", views.evidence_list, name="evidence"),
    path("witnesses/", views.witnesses_list, name="witnesses"),
    path("case-updates/", views.case_updates_list, name="case_updates"),
    path("assignments/", views.assignments_list, name="assignments"),
    path("assignments/create/", views.create_assignment, name="create_assignment"),
]