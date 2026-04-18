from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from .models import PatientDoctorMapping
from .serializers import MappingSerializer, MappingReadSerializer
from apps.patients.models import Patient


class MappingListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Retrieve all patient-doctor mappings."""
        mappings = PatientDoctorMapping.objects.select_related("patient", "doctor").all()
        serializer = MappingReadSerializer(mappings, many=True)
        return Response(
            {
                "success": True,
                "count": mappings.count(),
                "data": serializer.data,
            }
        )

    def post(self, request):
        """Assign a doctor to a patient."""
        serializer = MappingSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {
                "success": True,
                "message": "Doctor assigned to patient successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )


class MappingByPatientView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, patient_id):
        """Get all doctors assigned to a specific patient."""
        patient = get_object_or_404(Patient, pk=patient_id)
        mappings = PatientDoctorMapping.objects.select_related(
            "patient", "doctor"
        ).filter(patient=patient)

        serializer = MappingReadSerializer(mappings, many=True)
        return Response(
            {
                "success": True,
                "patient": patient.name,
                "count": mappings.count(),
                "data": serializer.data,
            }
        )


class MappingDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        """Remove a doctor from a patient (delete mapping by mapping id)."""
        mapping = get_object_or_404(PatientDoctorMapping, pk=pk)
        mapping.delete()
        return Response(
            {"success": True, "message": "Mapping removed successfully."},
            status=status.HTTP_200_OK,
        )
