from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from .models import Doctor
from .serializers import DoctorSerializer


class DoctorListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Retrieve all doctors."""
        doctors = Doctor.objects.all()

        # Optional filters via query params
        specialization = request.query_params.get("specialization")
        available = request.query_params.get("available")

        if specialization:
            doctors = doctors.filter(specialization__icontains=specialization)
        if available is not None:
            doctors = doctors.filter(available=available.lower() == "true")

        serializer = DoctorSerializer(doctors, many=True)
        return Response(
            {
                "success": True,
                "count": doctors.count(),
                "data": serializer.data,
            }
        )

    def post(self, request):
        """Add a new doctor."""
        serializer = DoctorSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {
                "success": True,
                "message": "Doctor created successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )


class DoctorDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        """Get details of a specific doctor."""
        doctor = get_object_or_404(Doctor, pk=pk)
        serializer = DoctorSerializer(doctor)
        return Response({"success": True, "data": serializer.data})

    def put(self, request, pk):
        """Update doctor details (full or partial)."""
        doctor = get_object_or_404(Doctor, pk=pk)
        serializer = DoctorSerializer(doctor, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {
                "success": True,
                "message": "Doctor updated successfully.",
                "data": serializer.data,
            }
        )

    def delete(self, request, pk):
        """Delete a doctor record."""
        doctor = get_object_or_404(Doctor, pk=pk)
        doctor.delete()
        return Response(
            {"success": True, "message": "Doctor deleted successfully."},
            status=status.HTTP_200_OK,
        )
