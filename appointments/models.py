from django.db import models

class Appointment(models.Model):
    client_name = models.CharField(max_length=100)
    client_phone = models.CharField(max_length=20)
    appointment_date = models.DateTimeField()
    notified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.client_name} - {self.appointment_date}"

class MessageLog(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    sent_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20)

    def __str__(self):
        return f"Mensaje para {self.appointment.client_name} en {self.sent_at}"
