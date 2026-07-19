from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Doctor, Patient, Appointment
from .forms import DoctorForm, PatientForm, AppointmentForm


def dashboard(request):
    context = {
        "patient_count": Patient.objects.count(),
        "doctor_count": Doctor.objects.count(),
        "appointment_count": Appointment.objects.count(),
        "recent_appointments": Appointment.objects.select_related("patient", "doctor")[:5],
    }
    return render(request, "hospital/dashboard.html", context)


# ---- Patients ----

def patient_list(request):
    patients = Patient.objects.all()
    return render(request, "hospital/patient_list.html", {"patients": patients})


def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, "hospital/patient_detail.html", {"patient": patient})


def patient_save(request, pk=None):
    patient = get_object_or_404(Patient, pk=pk) if pk else None
    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, "Patient saved.")
            return redirect("patient_list")
    else:
        form = PatientForm(instance=patient)
    return render(request, "hospital/patient_form.html", {"form": form, "patient": patient})


def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        patient.delete()
        messages.success(request, "Patient removed.")
        return redirect("patient_list")
    return render(request, "hospital/confirm_delete.html", {"object": patient, "type": "patient"})


# ---- Doctors ----

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, "hospital/doctor_list.html", {"doctors": doctors})


def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    return render(request, "hospital/doctor_detail.html", {"doctor": doctor})


def doctor_save(request, pk=None):
    doctor = get_object_or_404(Doctor, pk=pk) if pk else None
    if request.method == "POST":
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, "Doctor saved.")
            return redirect("doctor_list")
    else:
        form = DoctorForm(instance=doctor)
    return render(request, "hospital/doctor_form.html", {"form": form, "doctor": doctor})


def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == "POST":
        doctor.delete()
        messages.success(request, "Doctor removed.")
        return redirect("doctor_list")
    return render(request, "hospital/confirm_delete.html", {"object": doctor, "type": "doctor"})


# ---- Appointments ----

def appointment_list(request):
    appointments = Appointment.objects.select_related("patient", "doctor").all()
    return render(request, "hospital/appointment_list.html", {"appointments": appointments})


def appointment_save(request, pk=None):
    appointment = get_object_or_404(Appointment, pk=pk) if pk else None
    if request.method == "POST":
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, "Appointment saved.")
            return redirect("appointment_list")
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, "hospital/appointment_form.html", {"form": form, "appointment": appointment})


def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == "POST":
        appointment.delete()
        messages.success(request, "Appointment removed.")
        return redirect("appointment_list")
    return render(request, "hospital/confirm_delete.html", {"object": appointment, "type": "appointment"})
