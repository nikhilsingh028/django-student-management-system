
from rest_framework import serializers
from .models import Student
from .models import Attendance, Marks
from django.contrib.auth.models import User
from django.db import transaction
from .models import UserProfile, Teacher
from django.contrib.auth import get_user_model


User = get_user_model()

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



class StudentRegistrationSerializer(serializers.Serializer):

    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    name = serializers.CharField(max_length=100)
    age = serializers.IntegerField()
    course = serializers.CharField(max_length=100)
    phone = serializers.CharField(max_length=15)

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "Username already exists."
            )
        return value

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Email already exists."
            )

        if Student.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Student email already exists."
            )

        return value

    @transaction.atomic
    def create(self, validated_data):

        password = validated_data.pop("password")

        student_data = {
            "name": validated_data.pop("name"),
            "email": validated_data["email"],
            "age": validated_data.pop("age"),
            "course": validated_data.pop("course"),
            "phone": validated_data.pop("phone"),
        }

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        student = Student.objects.create(**student_data)

        UserProfile.objects.create(
            user=user,
            role="STUDENT",
            student=student
        )

        return user


class TeacherRegistrationSerializer(serializers.Serializer):

    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )
    teacher_id = serializers.PrimaryKeyRelatedField(
        queryset=Teacher.objects.all()
    )

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "This username already exists."
            )
        return value

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    @transaction.atomic
    def create(self, validated_data):

        teacher = validated_data.pop("teacher_id")
        password = validated_data.pop("password")

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        UserProfile.objects.create(
            user=user,
            role="TEACHER",
            teacher=teacher
        )

        return user
