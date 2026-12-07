from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("patients", "0002_patientreport"),
    ]

    operations = [
        migrations.AddField(
            model_name="patient",
            name="doctor_remarks",
            field=models.TextField(blank=True, default="No doctor remarks have been added yet."),
        ),
    ]
