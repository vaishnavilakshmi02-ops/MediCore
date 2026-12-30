from django import forms
from .models import Department, Doctor, Patient, Appointment, MedicalRecord, Invoice

class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

class DepartmentForm(StyledModelForm):
    class Meta:
        model = Department
        fields = ["name", "description"]

class DoctorForm(StyledModelForm):
    class Meta:
        model = Doctor
        fields = ["name", "specialization", "department", "phone", "email", "is_active"]

class PatientForm(StyledModelForm):
    class Meta:
        model = Patient
        fields = ["name", "date_of_birth", "gender", "phone", "email", "address"]
        widgets = {"date_of_birth": forms.DateInput(attrs={"type": "date"})}

class AppointmentForm(StyledModelForm):
    class Meta:
        model = Appointment
        fields = ["patient", "doctor", "appointment_at", "reason", "status"]
        widgets = {"appointment_at": forms.DateTimeInput(attrs={"type": "datetime-local"})}

class MedicalRecordForm(StyledModelForm):
    class Meta:
        model = MedicalRecord
        fields = ["patient", "doctor", "visit_date", "diagnosis", "consultation_notes"]
        widgets = {"visit_date": forms.DateInput(attrs={"type": "date"})}

class InvoiceForm(StyledModelForm):
    class Meta:
        model = Invoice
        fields = ["patient", "appointment", "amount", "description", "status"]
