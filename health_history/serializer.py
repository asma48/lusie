from rest_framework import serializers
from health_history.models import Condition, Allergy, Medication


class ConditionSerializer(serializers.ModelSerializer):

    class Meta:
        
        model = Condition
        fields = ['name', 'diagnosis_date' , 'notes', 'current_or_resolved']


class MedicationSerializer(serializers.ModelSerializer):

    class Meta:

        model = Medication
        fields = ['name', 'dosage', 'frequency', 'start_date', 'notes']


class AllergySerializer(serializers.ModelSerializer):

    class Meta:

        model = Allergy
        fields = ['substance', 'reaction', 'severity', 'notes']


