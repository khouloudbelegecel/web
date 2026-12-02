from django.contrib import admin

from .models import Doctor, Patient, Specialty, User
from AppointmentApp.models import Appointment
from django.contrib.auth.admin import UserAdmin

@admin.register(User)
class CustomUserAdmin(UserAdmin):
   add_fieldsets = UserAdmin.add_fieldsets + (
          ("informations",{
            'fields': ("email", "first_name", "last_name",)
          }
        ),
    )
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


class PatientAdmin(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
            return super().save_model(request, obj, form, change)
    def get_readonly_fields(self, request, obj=None):
        return ("national_id",) if obj else ()


class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
            return super().save_model(request, obj, form, change)
    def get_readonly_fields(self, request, obj=None):
        return ("license_number",) if obj else ()


admin.site.register(Patient, PatientAdmin)
admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Specialty)
