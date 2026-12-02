from django.contrib import admin
from django.utils import timezone
from datetime import timedelta

from .models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):
    title = "Date du rendez-vous"
    parameter_name = "filter"

    def lookups(self, request, model_admin):
        return [
            ("today", "Today"),
            ("upcoming", "Upcoming appointments"),
            ("this_week", "This week"),
        ]

    def queryset(self, request, queryset):
        today = timezone.now()

        if self.value() == "today":
            return queryset.filter(appointment_date__date=today)
        if self.value() == "upcoming":
            return queryset.filter(appointment_date__gte=today)
        if self.value() == "this_week":
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(appointment_date__range=(start, end))



@admin.action(description="make them confirmed")
def confirm_appointment(model, req, queryset):
    queryset.update(status='CONFIRMED')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = [confirm_appointment]
    list_display = (
        "reason",
        "status",
        "duration_minutes",
        "appointment_date",
    )
    list_filter = ("status", "appointment_date", DateAppointmentFilter)
    list_editable = ("status",)
    search_fields = ("reason", "status")
    ordering = ("-appointment_date",)
    fieldsets = (
        ("Description", {
            "fields": ("reason", "prescription", "status"),
        }),
        ("Date and Duration", {
            "fields": ("appointment_date", "duration_minutes"),
        }),
        ("Doctor and Patient", {
            "fields": ("doctor", "patient"),
        }),
        ("Planning", {
            "fields": ("created_at", "updated_at"),
        }),
    )
    readonly_fields = ("created_at", "updated_at")

