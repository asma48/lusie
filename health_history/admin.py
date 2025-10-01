from django.contrib import admin
from health_history.models import Condition, Medication, Allergy


@admin.register(Condition)
class ConditionAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'diagnosis_date' , 'notes', 'current_or_resolved', 'created_at']


@admin.register(Medication)
class MedicationAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'dosage', 'frequency', 'start_date', 'notes', 'created_at']


@admin.register(Allergy)
class AllergyAdmin(admin.ModelAdmin):
    list_display = ['id', 'substance', 'reaction', 'severity', 'notes', 'created_at']