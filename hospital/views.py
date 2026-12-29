from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Department, Doctor, Patient, Appointment, MedicalRecord, Invoice
from .forms import DepartmentForm, DoctorForm, PatientForm, AppointmentForm, MedicalRecordForm, InvoiceForm

@login_required
def dashboard(request):
    context = {
        "patients_count": Patient.objects.count(),
        "doctors_count": Doctor.objects.count(),
        "departments_count": Department.objects.count(),
        "appointments_count": Appointment.objects.count(),
        "recent_appointments": Appointment.objects.select_related("patient", "doctor").order_by("-appointment_at")[:6],
        "unpaid_count": Invoice.objects.filter(status="Unpaid").count(),
    }
    return render(request, "hospital/dashboard.html", context)

@login_required
def listing(request, section):
    config = {
        "patients": (Patient, ["name", "phone", "email"], "Patients"),
        "doctors": (Doctor, ["name", "specialization", "department", "phone"], "Doctors"),
        "departments": (Department, ["name", "description"], "Departments"),
        "appointments": (Appointment, ["patient", "doctor", "appointment_at", "status"], "Appointments"),
        "records": (MedicalRecord, ["patient", "doctor", "visit_date", "diagnosis"], "Medical records"),
        "billing": (Invoice, ["id", "patient", "amount", "status", "created_at"], "Invoices"),
    }
    if section not in config:
        return redirect("dashboard")
    model, fields, title = config[section]
    objects = model.objects.all().order_by("-pk")
    return render(request, "hospital/listing.html", {"objects": objects, "fields": fields, "title": title, "section": section})

@login_required
def create(request, section):
    forms = {"patients": PatientForm, "doctors": DoctorForm, "departments": DepartmentForm,
             "appointments": AppointmentForm, "records": MedicalRecordForm, "billing": InvoiceForm}
    if section not in forms:
        return redirect("dashboard")
    form = forms[section](request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Record saved successfully.")
        return redirect("listing", section=section)
    return render(request, "hospital/form.html", {"form": form, "section": section, "title": f"Add {section[:-1].title()}"})

@login_required
def delete(request, section, pk):
    models = {"patients": Patient, "doctors": Doctor, "departments": Department,
              "appointments": Appointment, "records": MedicalRecord, "billing": Invoice}
    if section not in models:
        return redirect("dashboard")
    obj = get_object_or_404(models[section], pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Record deleted.")
        return redirect("listing", section=section)
    return render(request, "hospital/confirm_delete.html", {"object": obj, "section": section})
