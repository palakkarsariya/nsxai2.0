from django.db import models

class Patient(models.Model):
    patient_name = models.CharField(max_length=100)
    age = models.IntegerField()
    sex = models.IntegerField(help_text="0=Female, 1=Male")
    cp = models.IntegerField(help_text="Chest pain type (0–3)")
    trestbps = models.IntegerField(help_text="Resting blood pressure")
    chol = models.IntegerField(help_text="Serum cholesterol")
    fbs = models.IntegerField(help_text="Fasting blood sugar (1=True)")
    restecg = models.IntegerField(help_text="Resting ECG (0–2)")
    thalach = models.IntegerField(help_text="Max heart rate")
    exang = models.IntegerField(help_text="Exercise-induced angina (1=Yes)")
    oldpeak = models.FloatField(help_text="ST depression")
    slope = models.IntegerField(help_text="Slope (0–2)")
    ca = models.IntegerField(help_text="Major vessels (0–3)")
    thal = models.IntegerField(help_text="Thalassemia (1–3)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} (Age: {self.age})"