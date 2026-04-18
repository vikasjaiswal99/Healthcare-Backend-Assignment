from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from .models import Patient
from .serializers import PatientSerializer


class PatientListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Retrieve all patients created by the authenticated user."""
        patients = Patient.objects.filter(created_by=request.user)
        serializer = PatientSerializer(patients, many=True)
        return Response(
            {
                "success": True,
                "count": patients.count(),
                "data": serializer.data,
            }
        )

    def post(self, request):
        """Add a new patient."""
        serializer = PatientSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by=request.user)
        return Response(
            {
                "success": True,
                "message": "Patient created successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )


class PatientDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def _get_patient(self, pk, user):
        return get_object_or_404(Patient, pk=pk, created_by=user)

    def get(self, request, pk):
        """Get details of a specific patient."""
        patient = self._get_patient(pk, request.user)
        serializer = PatientSerializer(patient)
        return Response({"success": True, "data": serializer.data})

    def put(self, request, pk):
        """Update patient details (full or partial)."""
        patient = self._get_patient(pk, request.user)
        serializer = PatientSerializer(patient, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {
                "success": True,
                "message": "Patient updated successfully.",
                "data": serializer.data,
            }
        )

    def delete(self, request, pk):
        """Delete a patient record."""
        patient = self._get_patient(pk, request.user)
        patient.delete()
        return Response(
            {"success": True, "message": "Patient deleted successfully."},
            status=status.HTTP_200_OK,
        )
