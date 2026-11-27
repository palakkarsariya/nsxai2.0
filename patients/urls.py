from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("register/", views.register_patient, name="register_patient"),
    path("diagnosis/", views.diagnosis_page, name="diagnosis_page"),  # placeholder
    path("patients_list/", views.patients_list, name="patients_list"),
    path("patients/<int:pk>/edit/", views.patient_edit, name="patient_edit"),
    path("patients/<int:pk>/delete/", views.patient_delete, name="patient_delete"),
]

