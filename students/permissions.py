
from rest_framework.permissions import BasePermission


class IsAdminRole(BasePermission):
    message = "Only administrators can access this resource."

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        if user.is_superuser:
            return True

        profile = getattr(user, "user_profile", None)

        return profile is not None and profile.role == "ADMIN"


class IsTeacherRole(BasePermission):
    message = "Only teachers can access this resource."

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        profile = getattr(user, "user_profile", None)

        return profile is not None and profile.role == "TEACHER"


class IsStudentRole(BasePermission):
    message = "Only students can access this resource."

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        profile = getattr(user, "user_profile", None)

        return profile is not None and profile.role == "STUDENT"
