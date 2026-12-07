from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Patient
from .models import Patient, PatientReport
from .nn_inference import predict
from .explain_local import explain


@login_required
def dashboard(request):
    return render(request, 'patients/dashboard.html')


@login_required
def patients_list(request):
    patients = Patient.objects.all()
    print(patients)

    context = {
        'patients': patients,
    }
    return render(request, 'patients/patients_list.html', context=context)

@login_required
def patient_edit(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        # Update fields manually from POST data
        patient.patient_name = request.POST.get("patient_name")
        patient.age = request.POST.get("age")
        patient.doctor_remarks = request.POST.get("doctor_remarks", "").strip()
        patient.sex = request.POST.get("sex")
        patient.cp = request.POST.get("cp")
        patient.trestbps = request.POST.get("trestbps")
        patient.chol = request.POST.get("chol")
        patient.fbs = request.POST.get("fbs")
        patient.restecg = request.POST.get("restecg")
        patient.thalach = request.POST.get("thalach")
        patient.exang = request.POST.get("exang")
        patient.oldpeak = request.POST.get("oldpeak")
        patient.slope = request.POST.get("slope")
        patient.ca = request.POST.get("ca")
        patient.thal = request.POST.get("thal")
        patient.save()
        save_patient_report(patient, source="edit")
        return redirect("patients_list")
    return render(request, "patients/patient_edit.html", {"patient": patient})

@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        patient.delete()
        return redirect("patients_list")

@login_required
def register_patient(request):
    if request.method == "POST":
        patient = Patient.objects.create(
            patient_name=request.POST["patient_name"],
            age=request.POST["age"],
            doctor_remarks=request.POST.get("doctor_remarks", "").strip(),
            sex=request.POST["sex"],
            cp=request.POST["cp"],
            trestbps=request.POST["trestbps"],
            chol=request.POST["chol"],
            fbs=request.POST["fbs"],
            restecg=request.POST["restecg"],
            thalach=request.POST["thalach"],
            exang=request.POST["exang"],
            oldpeak=request.POST["oldpeak"],
            slope=request.POST["slope"],
            ca=request.POST["ca"],
            thal=request.POST["thal"],
        )
        save_patient_report(patient, source="registration")
        return redirect("diagnosis_page")
    return render(request, "patients/register_patient.html")

def save_patient_report(patient, source):
    label, probability = predict(patient)
    explanation = explain(patient, label, probability)

    return PatientReport.objects.create(
        patient=patient,
        label=label,
        probability=probability,
        explanation=explanation,
        source=source,
        patient_name=patient.patient_name,
        age=patient.age,
        doctor_remarks=patient.doctor_remarks,
        sex=patient.sex,
        cp=patient.cp,
        trestbps=patient.trestbps,
        chol=patient.chol,
        fbs=patient.fbs,
        restecg=patient.restecg,
        thalach=patient.thalach,
        exang=patient.exang,
        oldpeak=patient.oldpeak,
        slope=patient.slope,
        ca=patient.ca,
        thal=patient.thal,
    )

@login_required
def diagnosis_page(request):
    patients = Patient.objects.all().order_by('-created_at')
    result = None

    if request.method == "POST":
        patient_id = request.POST.get("patient_id")
        if patient_id:
            patient = Patient.objects.get(id=patient_id)
            report = save_patient_report(patient, source="diagnosis")
            result = {
                "patient": patient,
                "label": report.label,
                "prob": report.probability,
                "explanation": report.explanation
            }

    return render(request, "patients/diagnosis.html", {
        "patients": patients,
        "result": result
    })

# ==========================================
# CUSTOMER REPORT PAGE
# ==========================================

def customer_report(request):
    result = None
    error = None

    if request.method == "POST":
        patient_id = request.POST.get("patient_id", "").strip()
        patient_name = request.POST.get("patient_name", "").strip()
        age = request.POST.get("age", "").strip()

        # Check that all details are entered
        if not patient_id or not patient_name or not age:
            error = "Please enter your Patient ID, full name and age."

        else:
            normalized_id = patient_id.upper()
            if normalized_id.startswith("25ES0"):
                id_suffix = normalized_id[5:]
            else:
                id_suffix = normalized_id

            if id_suffix.isdecimal() and len(id_suffix) <= 19:
                lookup_id = int(id_suffix)
                if lookup_id > 9223372036854775807:
                    lookup_id = None
            else:
                lookup_id = None

            if not lookup_id:
                error = "Enter a valid Patient ID, such as 25ES01."
            elif not age.isdecimal() or len(age) > 3 or not 1 <= int(age) <= 120:
                error = "Enter a valid age between 1 and 120."
            else:
                patient = Patient.objects.filter(
                    id=lookup_id,
                    patient_name__iexact=patient_name,
                    age=int(age)
                ).first()

                if patient is None:
                    error = (
                        "No matching patient report was found. "
                        "Please check your details and try again."
                    )

                else:
                    report = patient.reports.first()
                    result = {
                        "patient": patient,
                        "report": report,
                        "label": report.label if report else None,
                        "prob": report.probability if report else None,
                        "explanation": report.explanation if report else None
                    }

    return render(
        request,
        "patients/customer_report.html",
        {
            "result": result,
            "error": error
        }
    )