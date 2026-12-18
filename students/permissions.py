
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


from rest_framework.permissions import BasePermission


class IsStudentOwner(BasePermission):

    message = "You can only access your own records."

    def has_object_permission(self, request, view, obj):

        profile = getattr(
            request.user,
            "user_profile",
            None
        )

        if not profile or not profile.student:
            return False

        # For Student objects
        if hasattr(obj, "user_account"):
            return obj.user_account.user_id == request.user.id

        # For Attendance and Marks objects
        if hasattr(obj, "student"):
            return obj.student_id == profile.student.id

        return False



class IsTeacherOwner(BasePermission):

    message = "You can only access records of your assigned students."

    def has_object_permission(self, request, view, obj):

        profile = getattr(
            request.user,
            "user_profile",
            None
        )

        if not profile or not profile.teacher:
            return False

        teacher = profile.teacher

        # Student object
        if hasattr(obj, "teacher_id"):
            return obj.teacher_id == teacher.id

        # Attendance or Marks object
        if hasattr(obj, "student"):
            return obj.student.teacher_id == teacher.id

        return False   