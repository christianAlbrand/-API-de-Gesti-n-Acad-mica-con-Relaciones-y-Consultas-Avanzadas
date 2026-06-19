from rest_framework import serializers
from .models import Student, Course, Enrollment


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"


class EnrollmentSerializer(serializers.ModelSerializer):

    student_name = serializers.CharField(
        source="student.name",
        read_only=True
    )

    course_name = serializers.CharField(
        source="course.name",
        read_only=True
    )

    class Meta:
        model = Enrollment
        fields = [
            "id",
            "student",
            "student_name",
            "course",
            "course_name",
            "enrollment_date",
            "final_grade"
        ]

    def validate(self, data):

        if self.instance is None:

            if Enrollment.objects.filter(
                student=data["student"],
                course=data["course"]
            ).exists():

                raise serializers.ValidationError(
                    "El estudiante ya esta inscrito en este curso."
                )

        return data