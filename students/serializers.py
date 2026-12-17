
from rest_framework import serializers
from .models import Student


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