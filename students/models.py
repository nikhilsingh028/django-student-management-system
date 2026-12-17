
from django.db import models
from django.db.models import Q
from django.core.validators import MinValueValidator
from decimal import Decimal
from django.conf import settings

class StudentManager(models.Manager):

    def adults(self):
        return self.filter(age__gte=18)

    def minors(self):
        return self.filter(age__lt=18)

    def by_course(self, course_name):
        return self.filter(course__iexact=course_name)

    def total_students(self):
        return self.count()


class Student(models.Model):

    objects = StudentManager()

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField()
    course = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)

    teacher = models.ForeignKey(
        "Teacher",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="students"
    )

    courses = models.ManyToManyField(
        "Course",
        related_name="students",
        blank=True
    )

    def __str__(self):
        return self.name


class Student2(models.Model):

    name = models.CharField(max_length=100)

    marks1 = models.PositiveIntegerField(default=0)
    marks2 = models.PositiveIntegerField(default=0)
    marks3 = models.PositiveIntegerField(default=0)

    def total_marks(self):
        return self.marks1 + self.marks2 + self.marks3

    def percentage(self):

        total = self.total_marks()

        return (total / 300) * 100

    def result(self):

        if self.percentage() >= 40:
            return "Pass"

        return "Fail"        


class StudentProfile(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="profile",
        null=True,
        blank=True
    )
    name = models.CharField(max_length=100)
    profile_picture = models.ImageField(
        upload_to="profile_pictures/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)

    def __str__(self):
        return self.name


from django.db import models


class StudentUpload(models.Model):

    name = models.CharField(max_length=100)

    profile_picture = models.ImageField(
        upload_to="profile_pictures/",
        blank=True,
        null=True
    )

    document = models.FileField(
        upload_to="documents/",
        blank=True,
        null=True
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name 

class Attendance(models.Model):

    STATUS_CHOICES = [
        ("PRESENT", "Present"),
        ("ABSENT", "Absent"),
        ("LATE", "Late"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="attendance_records"
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="attendance_records"
    )

    date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="PRESENT"
    )

    marked_by = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="marked_attendance"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "course", "date"],
                name="unique_student_course_attendance_date"
            )
        ]
        ordering = ["-date"]

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"


class Marks(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="marks_records"
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="marks_records"
    )

    exam_name = models.CharField(max_length=100)

    marks_obtained = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))]
    )

    total_marks = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))]
    )

    exam_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "course", "exam_name"],
                name="unique_student_course_exam"
            )
        ]
        ordering = ["-exam_date"]

    def percentage(self):
        if self.total_marks <= 0:
            return 0

        return (
            self.marks_obtained / self.total_marks
        ) * 100

    def result(self):
        if self.percentage() >= 40:
            return "Pass"

        return "Fail"

    def __str__(self):
        return f"{self.student.name} - {self.exam_name}"



class UserProfile(models.Model):

    ROLE_CHOICES = [
        ("ADMIN", "Admin"),
        ("TEACHER", "Teacher"),
        ("STUDENT", "Student"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="user_profile"
    )

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default="STUDENT"
    )

    student = models.OneToOneField(
        Student,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_account"
    )

    teacher = models.OneToOneField(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_account"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"
   