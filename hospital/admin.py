from django.contrib import admin
from .models import Department, Doctor, Patient, Appointment, MedicalRecord, Prescription, Invoice

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("name", "specialization", "department", "phone", "is_active")
    list_filter = ("department", "is_active")
    search_fields = ("name", "specialization")

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "created_at")
    search_fields = ("name", "phone", "email")

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "appointment_at", "status")
    list_filter = ("status", "doctor")
    search_fields = ("patient__name", "doctor__name")

class PrescriptionInline(admin.TabularInline):
    model = Prescription
    extra = 1

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "visit_date")
    inlines = [PrescriptionInline]

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "amount", "status", "created_at")
    list_filter = ("status",)
