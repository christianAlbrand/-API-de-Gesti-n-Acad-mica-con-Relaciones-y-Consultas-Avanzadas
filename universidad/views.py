from django.db.models import Avg, Count
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Student, Course, Enrollment
from .serializers import (
    StudentSerializer,
    CourseSerializer,
    EnrollmentSerializer
)


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    # Buscar estudiantes por nombre
    def get_queryset(self):
        queryset = Student.objects.all()

        name = self.request.query_params.get("name")

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset

    # Cursos de un estudiante
    @action(detail=True, methods=["get"])
    def courses(self, request, pk=None):

        student = self.get_object()

        courses = Course.objects.filter(
            enrollments__student=student
        )

        serializer = CourseSerializer(courses, many=True)

        return Response(serializer.data)

    # Estudiantes con promedio mayor a 90
    @action(detail=False, methods=["get"])
    def top(self, request):

        students = Student.objects.annotate(
            average=Avg("enrollments__final_grade")
        ).filter(
            average__gt=90
        )

        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    # Estudiantes inscritos en un curso
    @action(detail=True, methods=["get"])
    def students(self, request, pk=None):

        course = self.get_object()

        students = Student.objects.filter(
            enrollments__course=course
        )

        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)

    # Cursos con más de 5 estudiantes
    @action(detail=False, methods=["get"])
    def popular(self, request):

        courses = Course.objects.annotate(
            total=Count("enrollments")
        ).filter(
            total__gt=5
        )

        serializer = CourseSerializer(courses, many=True)

        return Response(serializer.data)


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer