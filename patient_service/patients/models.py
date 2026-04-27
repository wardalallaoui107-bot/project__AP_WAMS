from django.db import models

class Patient(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    contact_info = models.CharField(max_length=200, blank=True)
    assigned_doctor_id = models.IntegerField(null=True, blank=True) # References User ID in auth_service
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Consultation(models.Model):
    patient = models.ForeignKey(Patient, related_name='consultations', on_delete=models.CASCADE)
    doctor_id = models.IntegerField() # References User ID in auth_service
    date = models.DateTimeField(auto_now_add=True)
    scanner_image_url = models.CharField(max_length=500, blank=True)
    ai_result = models.CharField(max_length=100, blank=True)
    ai_confidence = models.FloatField(null=True, blank=True)
    medical_notes = models.TextField(blank=True)

    def __str__(self):
        return f"Consultation for {self.patient} on {self.date}"
