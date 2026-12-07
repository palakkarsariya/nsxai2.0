from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'patients/dashboard.html')

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Patient

@login_required
def patients_list(request):
    patients = Patient.objects.all()
    print(patients)

    context = {
        'patients': patients,
    }
    return render(request, 'patients/patients_list.html', context=context)

from django.shortcuts import render, get_object_or_404, redirect
from .models import Patient
from django.contrib.auth.decorators import login_required

@login_required
def patient_edit(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        # Update fields manually from POST data
        patient.patient_name = request.POST.get("patient_name")
        patient.age = request.POST.get("age")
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
        Patient.objects.create(
            patient_name=request.POST["patient_name"],
            age=request.POST["age"],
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
        return redirect("diagnosis_page")
    return render(request, "patients/register_patient.html")

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Patient

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Patient
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Patient
from .nn_inference import predict
from .explain_local import explain

@login_required
def diagnosis_page(request):
    patients = Patient.objects.all().order_by('-created_at')
    result = None

    if request.method == "POST":
        patient_id = request.POST.get("patient_id")
        if patient_id:
            patient = Patient.objects.get(id=patient_id)
            label, prob = predict(patient)
            explanation = explain(patient, label, prob)
            result = {
                "patient": patient,
                "label": label,
                "prob": prob,
                "explanation": explanation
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

        elif not patient_id.isdigit() or not age.isdigit():
            error = "Please enter a valid Patient ID and age."

        else:
            # Find a patient matching all three details
            patient = Patient.objects.filter(
                id=int(patient_id),
                patient_name__iexact=patient_name,
                age=int(age)
            ).first()

            if patient is None:
                error = (
                    "No matching patient report was found. "
                    "Please check your details and try again."
                )

            else:
                # Generate the prediction and explanation
                label, prob = predict(patient)
                explanation = explain(patient, label, prob)

                result = {
                    "patient": patient,
                    "label": label,
                    "prob": prob,
                    "explanation": explanation
                }

    return render(
        request,
        "patients/customer_report.html",
        {
            "result": result,
            "error": error
        }
    )