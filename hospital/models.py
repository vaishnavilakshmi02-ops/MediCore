from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    def __str__(self): return self.name

class Doctor(models.Model):
    name = models.CharField(max_length=120)
    specialization = models.CharField(max_length=120)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    is_active = models.BooleanField(default=True)
    def __str__(self): return f"Dr. {self.name}"

class Patient(models.Model):
    GENDER_CHOICES = [("Female", "Female"), ("Male", "Male"), ("Other", "Other")]
    name = models.CharField(max_length=120)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class Appointment(models.Model):
    STATUS_CHOICES = [("Scheduled", "Scheduled"), ("Completed", "Completed"), ("Cancelled", "Cancelled")]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="appointments")
    doctor = models.ForeignKey(Doctor, on_delete=models.PROTECT, related_name="appointments")
    appointment_at = models.DateTimeField()
    reason = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="Scheduled")
    def __str__(self): return f"{self.patient} - {self.appointment_at:%d %b %Y %H:%M}"

class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="records")
    doctor = models.ForeignKey(Doctor, on_delete=models.PROTECT)
    visit_date = models.DateField()
    diagnosis = models.TextField()
    consultation_notes = models.TextField(blank=True)
    def __str__(self): return f"Record: {self.patient} ({self.visit_date})"

class Prescription(models.Model):
    record = models.ForeignKey(MedicalRecord, on_delete=models.CASCADE, related_name="prescriptions")
    medicine = models.CharField(max_length=150)
    dosage = models.CharField(max_length=100)
    instructions = models.TextField(blank=True)
    def __str__(self): return self.medicine

class Invoice(models.Model):
    STATUS_CHOICES = [("Unpaid", "Unpaid"), ("Paid", "Paid")]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="invoices")
    appointment = models.ForeignKey(Appointment, on_delete=models.SET_NULL, null=True, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="Unpaid")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Invoice #{self.pk} - {self.patient}"
