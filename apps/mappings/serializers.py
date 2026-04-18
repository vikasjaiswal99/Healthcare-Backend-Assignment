from rest_framework import serializers
from .models import PatientDoctorMapping
from apps.patients.serializers import PatientSerializer
from apps.doctors.serializers import DoctorSerializer


class MappingSerializer(serializers.ModelSerializer):
    patient_detail = PatientSerializer(source="patient", read_only=True)
    doctor_detail = DoctorSerializer(source="doctor", read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = (
            "id",
            "patient",
            "doctor",
            "patient_detail",
            "doctor_detail",
            "notes",
            "assigned_at",
        )
        read_only_fields = ("id", "assigned_at", "patient_detail", "doctor_detail")

    def validate(self, attrs):
        patient = attrs.get("patient")
        doctor = attrs.get("doctor")
        if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
            raise serializers.ValidationError(
                "This doctor is already assigned to this patient."
            )
        return attrs


class MappingReadSerializer(serializers.ModelSerializer):
    """Lightweight serializer for list views with nested details."""
    patient_name = serializers.CharField(source="patient.name", read_only=True)
    doctor_name = serializers.CharField(source="doctor.name", read_only=True)
    doctor_specialization = serializers.CharField(
        source="doctor.specialization", read_only=True
    )

    class Meta:
        model = PatientDoctorMapping
        fields = (
            "id",
            "patient",
            "patient_name",
            "doctor",
            "doctor_name",
            "doctor_specialization",
            "notes",
            "assigned_at",
        )
