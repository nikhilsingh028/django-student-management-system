
from rest_framework import serializers
from .models import Student
from .models import Attendance, Marks

class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student

        fields = [
            "id",
            "name",
            "email",
            "age",
            "course",
            "phone",
            "created_at",
            "teacher",
            "courses",
        ]

        read_only_fields = ["id", "created_at"]

    def validate_age(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Student age must be greater than zero."
            )

        return value


# ModelSerializer -> It automatically creates serializer fields based on your Django model.

# class Meta -> It provides configuration information to the serializer.

# model = Student -> It tells DRF which model to use.

# fields = "__all__" -> It includes all fields from the Student model.

class AttendanceSerializer(serializers.ModelSerializer):

    student_name = serializers.CharField(
        source="student.name",
        read_only=True
    )

    course_name = serializers.CharField(
        source="course.name",
        read_only=True
    )

    class Meta:
        model = Attendance
        fields = [
            "id",
            "student",
            "student_name",
            "course",
            "course_name",
            "date",
            "status",
            "marked_by",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


class MarksSerializer(serializers.ModelSerializer):

    student_name = serializers.CharField(
        source="student.name",
        read_only=True
    )

    course_name = serializers.CharField(
        source="course.name",
        read_only=True
    )

    percentage = serializers.SerializerMethodField()
    result = serializers.SerializerMethodField()

    class Meta:
        model = Marks
        fields = [
            "id",
            "student",
            "student_name",
            "course",
            "course_name",
            "exam_name",
            "marks_obtained",
            "total_marks",
            "exam_date",
            "percentage",
            "result",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "percentage",
            "result",
        ]

    def get_percentage(self, obj):
        return round(float(obj.percentage()), 2)

    def get_result(self, obj):
        return obj.result()
