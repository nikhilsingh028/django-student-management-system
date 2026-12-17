from django.contrib import admin
from .models import StudentUpload
from .models import Student
from .models import Attendance, Marks
from .models import UserProfile

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "email",
        "age",
        "course",
        "phone",
        "created_at"
    )

    search_fields = (
        "name",
        "email",
        "course"
    )

    list_filter = (
        "course",
        "age"
    )

    ordering = ("-created_at",)

    readonly_fields = ("created_at",)

    list_per_page = 10



admin.site.register(StudentUpload)    


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "student",
        "course",
        "date",
        "status",
        "marked_by",
    )

    list_filter = ("status", "date", "course")

    search_fields = (
        "student__name",
        "student__email",
        "course__name",
    )

    ordering = ("-date",)


@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "student",
        "course",
        "exam_name",
        "marks_obtained",
        "total_marks",
        "exam_date",
    )

    list_filter = ("course", "exam_name", "exam_date")

    search_fields = (
        "student__name",
        "student__email",
        "exam_name",
    )

    ordering = ("-exam_date",)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "role",
        "student",
        "teacher",
        "created_at",
    )

    list_filter = ("role",)

    search_fields = (
        "user__username",
        "user__email",
    )