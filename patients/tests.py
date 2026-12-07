from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Patient, PatientReport


class CustomerReportTests(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create(
            patient_name="Test Patient",
            age=45,
            sex=1,
            cp=0,
            trestbps=120,
            chol=200,
            fbs=0,
            restecg=0,
            thalach=150,
            exang=0,
            oldpeak=1.0,
            slope=1,
            ca=0,
            thal=2,
        )
        self.report = PatientReport.objects.create(
            patient=self.patient,
            label="Low risk",
            probability=92.5,
            explanation="Test explanation",
            source="diagnosis",
            patient_name=self.patient.patient_name,
            age=self.patient.age,
            sex=self.patient.sex,
            cp=self.patient.cp,
            trestbps=self.patient.trestbps,
            chol=self.patient.chol,
            fbs=self.patient.fbs,
            restecg=self.patient.restecg,
            thalach=self.patient.thalach,
            exang=self.patient.exang,
            oldpeak=self.patient.oldpeak,
            slope=self.patient.slope,
            ca=self.patient.ca,
            thal=self.patient.thal,
        )

    @patch("patients.views.predict", return_value=("Low risk", 92.5))
    @patch("patients.views.explain", return_value="Test explanation")
    def test_lookup_accepts_displayed_patient_id(self, explain, predict):
        response = self.client.post(reverse("customer_report"), {
            "patient_id": f"25ES0{self.patient.id}",
            "patient_name": self.patient.patient_name,
            "age": str(self.patient.age),
        })

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test explanation")
        predict.assert_not_called()
        explain.assert_not_called()

    @patch("patients.views.predict", return_value=("Low risk", 92.5))
    @patch("patients.views.explain", return_value="Test explanation")
    def test_lookup_still_accepts_numeric_patient_id(self, explain, predict):
        response = self.client.post(reverse("customer_report"), {
            "patient_id": str(self.patient.id),
            "patient_name": self.patient.patient_name,
            "age": str(self.patient.age),
        })

        self.assertContains(response, "Test explanation")
        predict.assert_not_called()
        explain.assert_not_called()

    def test_malformed_patient_id_shows_helpful_error(self):
        response = self.client.post(reverse("customer_report"), {
            "patient_id": "not-an-id",
            "patient_name": self.patient.patient_name,
            "age": str(self.patient.age),
        })

        self.assertContains(response, "Enter a valid Patient ID, such as 25ES01.")


class SavedReportTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="testpass")
        self.client.force_login(self.user)
        self.patient = Patient.objects.create(
            patient_name="Saved Report Patient",
            age=50,
            sex=1,
            cp=1,
            trestbps=130,
            chol=210,
            fbs=0,
            restecg=1,
            thalach=140,
            exang=0,
            oldpeak=1.2,
            slope=1,
            ca=0,
            thal=2,
        )

    @patch("patients.views.predict", return_value=("High risk", 0.82))
    @patch("patients.views.explain", return_value="Saved diagnosis explanation")
    def test_direct_diagnosis_saves_report(self, explain, predict):
        response = self.client.post(reverse("diagnosis_page"), {
            "patient_id": str(self.patient.id),
        })

        self.assertEqual(response.status_code, 200)
        report = PatientReport.objects.get(patient=self.patient)
        self.assertEqual(report.source, "diagnosis")
        self.assertEqual(report.label, "High risk")
        self.assertEqual(report.explanation, "Saved diagnosis explanation")
        predict.assert_called_once_with(self.patient)
        explain.assert_called_once()

    def test_customer_can_see_patient_details_when_report_is_unavailable(self):
        response = self.client.post(reverse("customer_report"), {
            "patient_id": f"25ES0{self.patient.id}",
            "patient_name": self.patient.patient_name,
            "age": str(self.patient.age),
        })

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Report Not Available")
        self.assertContains(response, "Please contact NSXAI doctors")
        self.assertContains(response, self.patient.patient_name)
