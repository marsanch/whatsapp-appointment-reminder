from django.contrib import admin
from .models import Appointment, MessageLog

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("client_name", "client_phone", "appointment_date", "notified")
    search_fields = ("client_name", "client_phone")

@admin.register(MessageLog)
class MessageLogAdmin(admin.ModelAdmin):
    list_display = ("appointment", "sent_at", "status")
    search_fields = ("appointment__client_name",)
