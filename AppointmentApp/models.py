from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from AccountApp.models import Doctor, Patient


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        CONFIRMED = "CONFIRMED", "Confirmé"
        CANCELLED = "CANCELLED", "Annulé"

    reason = models.TextField()
    prescription = models.FileField(
        blank=True,
        upload_to="prescriptions/",
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])],
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="appointments",
    )

    def clean(self):
        super().clean()
        if self.appointment_date is None:
            return

        date_was_modified = self.pk is None
        if self.pk is not None:
            original_date = type(self).objects.filter(pk=self.pk).values_list(
                "appointment_date", flat=True
            ).first()
            date_was_modified = original_date != self.appointment_date

        if date_was_modified and self.appointment_date <= timezone.now():
            raise ValidationError({
                "appointment_date": "La date du rendez-vous doit être postérieure à la date et l'heure actuelles."
            })

    class Meta:
        ordering = ["appointment_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date"],
                name="unique_doctor_appointment_date",
                violation_error_message="Ce médecin possède déjà un rendez-vous à cette date.",
            )
        ]

    def __str__(self):
        return f"Le rendez-vous concerne {self.reason}"