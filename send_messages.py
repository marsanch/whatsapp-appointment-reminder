import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'whatsapp_reminder.settings')
django.setup()

from appointments.models import Appointment, MessageLog
from django.utils import timezone
from twilio.rest import Client

if __name__ == "__main__":
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    whatsapp_from = os.getenv('TWILIO_WHATSAPP_FROM')
    client = Client(account_sid, auth_token)

    now = timezone.now()
    appointments = Appointment.objects.filter(appointment_date__gte=now, notified=False)
    for appointment in appointments:
        if MessageLog.objects.filter(appointment=appointment).exists():
            print(f"Ya se envió recordatorio a {appointment.client_name}")
            continue
        try:
            message = client.messages.create(
                body=f"Hola {appointment.client_name}, recuerda tu cita el {appointment.appointment_date}.",
                from_=f"whatsapp:{whatsapp_from}",
                to=f"whatsapp:{appointment.client_phone}"
            )
            MessageLog.objects.create(appointment=appointment, status='sent')
            appointment.notified = True
            appointment.save()
            print(f"Recordatorio enviado a {appointment.client_name}")
        except Exception as e:
            MessageLog.objects.create(appointment=appointment, status='error')
            print(f"Error enviando a {appointment.client_name}: {e}")
