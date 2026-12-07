from django.db import models

class Patient(models.Model):
    patient_name = models.CharField(max_length=100, default="Unknown Patient")
    age = models.IntegerField(default=18)
    doctor_remarks = models.TextField(blank=True, default="No doctor remarks have been added yet.")
    sex = models.IntegerField(default=0, help_text="0=Female, 1=Male")
    cp = models.IntegerField(default=0, help_text="Chest pain type (0–3)")
    trestbps = models.IntegerField(default=120, help_text="Resting blood pressure")
    chol = models.IntegerField(default=200, help_text="Serum cholesterol")
    fbs = models.IntegerField(default=0, help_text="Fasting blood sugar (1=True)")
    restecg = models.IntegerField(default=0, help_text="Resting ECG (0–2)")
    thalach = models.IntegerField(default=150, help_text="Max heart rate")
    exang = models.IntegerField(default=0, help_text="Exercise-induced angina (1=Yes)")
    oldpeak = models.FloatField(default=0.0, help_text="ST depression")
    slope = models.IntegerField(default=1, help_text="Slope (0–2)")
    ca = models.IntegerField(default=0, help_text="Major vessels (0–3)")
    thal = models.IntegerField(default=2, help_text="Thalassemia (1–3)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} (Age: {self.age})"


class PatientReport(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="reports",
    )
    label = models.CharField(max_length=100, default="Report Pending")
    probability = models.FloatField(default=0.0)
    explanation = models.TextField(default="A diagnosis report has not been generated yet.")
    source = models.CharField(max_length=20, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    patient_name = models.CharField(max_length=100, default="Unknown Patient")
    age = models.IntegerField(default=18)
    doctor_remarks = models.TextField(blank=True, default="No doctor remarks have been added yet.")
    sex = models.IntegerField(default=0)
    cp = models.IntegerField(default=0)
    trestbps = models.IntegerField(default=120)
    chol = models.IntegerField(default=200)
    fbs = models.IntegerField(default=0)
    restecg = models.IntegerField(default=0)
    thalach = models.IntegerField(default=150)
    exang = models.IntegerField(default=0)
    oldpeak = models.FloatField(default=0.0)
    slope = models.IntegerField(default=1)
    ca = models.IntegerField(default=0)
    thal = models.IntegerField(default=2)

    class Meta:
        ordering = ["-created_at"]