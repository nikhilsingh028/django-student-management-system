from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count, Avg
from django.http import HttpResponse
from django.core.paginator import Paginator
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib import messages
from django import forms
from rest_framework import generics
from .models import Attendance, Marks
from .serializers import AttendanceSerializer, MarksSerializer
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from .serializers import TeacherRegistrationSerializer
from rest_framework.permissions import IsAdminUser
from rest_framework.exceptions import PermissionDenied

from .serializers import StudentSerializer
from rest_framework.permissions import AllowAny
from .serializers import StudentRegistrationSerializer


from .forms import (
    StudentUploadForm,
    StudentForm,
    ContactForm,
    RegisterForm,
)
from .forms import (
    StudentForm,
    StudentAdmissionForm,
    ContactForm,
    RegisterForm,
    StudentUploadForm,
)

from .models import (
    Student,
    Teacher,
    Course,
    StudentProfile,
    StudentUpload,
    Attendance,
    Marks,
)

from .permissions import IsAdminRole

def get_logged_in_teacher(user):
    profile = get_object_or_404(
        UserProfile,
        user=user,
        role="TEACHER"
    )

    if profile.teacher is None:
        raise Http404("Teacher profile is not linked.")

    return profile.teacher

def student_list(request):

    # Get search query from URL
    query = request.GET.get("q", "")

    # Get all students
    students = Student.objects.all().order_by("-created_at")

    # Apply search
    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(course__icontains=query)
        )

    # Pagination: 10 students per page
    paginator = Paginator(students, 10)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    context = {
        "students": page_obj.object_list,
        "page_obj": page_obj,
        "query": query
    }

    return render(
        request,
        "students/student_list.html",
        context
    )


# DASHBOARD
def dashboard(request):

    total_students = Student.objects.count()

    recent_students = Student.objects.order_by("-created_at")[:5]

    context = {
        "total_students": total_students,
        "recent_students": recent_students
    }

    return render(request, "students/dashboard.html", context)



# CREATE: ADD STUDENT
def student_create(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("student_list")

    else:

        form = StudentForm()

    return render(
        request,
        "students/student_form.html",
        {
            "form": form,
            "title": "Add New Student"
        }
    )


def student_detail(request, student_id):

    try:
        student = Student.objects.get(id=student_id)

    except Student.DoesNotExist:
        return HttpResponse("Student not found!")

    return render(
        request,
        "students/student_detail.html",
        {"student": student}
    )

# UPDATE: EDIT STUDENT
def student_update(request, student_id):

    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":

        form = StudentForm(request.POST, instance=student)

        if form.is_valid():

            form.save()

            return redirect("student_list")

    else:

        form = StudentForm(instance=student)

    return render(
        request,
        "students/student_form.html",
        {
            "form": form,
            "title": "Update Student"
        }
    )


# DELETE: DELETE STUDENT
def student_delete(request, student_id):

    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":

        student.delete()

        return redirect("student_list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student}
    )


def advanced_dashboard(request):

    # Q object: Python OR Java
    students = Student.objects.filter(
        Q(course="Python") | Q(course="Java")
    )

    # Aggregate: Overall statistics
    statistics = Student.objects.aggregate(
        total_students=Count("id"),
        average_age=Avg("age")
    )

    # Annotate: Number of students per teacher
    teachers = Teacher.objects.annotate(
        student_count=Count("students")
    )

    context = {
        "students": students,
        "statistics": statistics,
        "teachers": teachers,
    }

    return render(
        request,
        "students/advanced_dashboard.html",
        context
    )


def contact_view(request):

    if request.method == "POST":

        form = ContactForm(request.POST)

        if form.is_valid():

            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            message = form.cleaned_data["message"]

            print(name, email, message)

            return render(
                request,
                "students/contact_success.html"
            )

    else:
        form = ContactForm()

    return render(
        request,
        "students/contact.html",
        {"form": form}
    )

def student_edit(request, student_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    if request.method == "POST":

        form = StudentAdmissionForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect("student_list")

    else:

        form = StudentAdmissionForm(
            instance=student
        )

    return render(
        request,
        "students/student_admission.html",
        {"form": form}
    )   

'''
class StudentCreateView(CreateView):

    model = Student

    fields = [
        "name",
        "email",
        "age",
        "course",
        "phone"
    ]

    template_name = "students/student_form.html"

    success_url = reverse_lazy("student_list")

'''

def register_view(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("login")

    else:

        form = RegisterForm()

    return render(
        request,
        "registration/register.html",
        {"form": form}
    )       


def create_session(request):
    request.session["username"] = "nikhil"
    request.session["course"] = "Django"

    return HttpResponse("Session created successfully!")


def read_session(request):
    username = request.session.get("username", "Guest")
    course = request.session.get("course", "No course selected")

    return HttpResponse(
        f"Username: {username}, Course: {course}"
    )

def update_session(request):
    request.session["username"] = "Rahul"

    return HttpResponse("Session updated!")

def delete_session_key(request):
    request.session.pop("course", None)

    return HttpResponse("Course removed from session!")

def delete_session(request):
    request.session.flush()

    return HttpResponse("Session completely cleared!")

def set_session_expiry(request):
    request.session["username"] = "nikhil"

    # Session expires after 10 minutes
    request.session.set_expiry(600)

    return HttpResponse("Session expiry set to 10 minutes!")


def create_cookie(request):
    response = HttpResponse("Cookie created successfully!")

    response.set_cookie(
        "username",
        "nikhil",
        max_age=3600
    )

    return response

def read_cookie(request):
    username = request.COOKIES.get("username", "Guest")

    return HttpResponse(f"Welcome {username}")


def update_cookie(request):
    response = HttpResponse("Cookie updated!")

    response.set_cookie(
        "username",
        "Rahul",
        max_age=3600
    )

    return response

def delete_cookie(request):
    response = HttpResponse("Cookie deleted!")

    response.delete_cookie("username")

    return response


def all_messages(request):

    messages.debug(request, "This is a debug message.")

    messages.info(request, "Your profile was viewed.")

    messages.success(request, "Student added successfully!")

    messages.warning(request, "Please update your details.")

    messages.error(request, "Unable to process your request.")

    return redirect("message_page")



def upload_student_file(request):

    if request.method == "POST":

        form = StudentUploadForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Student files uploaded successfully!"
            )

            return redirect("upload_student_file")

    else:

        form = StudentUploadForm()

    return render(
        request,
        "students/upload.html",
        {"form": form}
    )


def uploaded_files(request):

    uploads = StudentUpload.objects.all().order_by("-uploaded_at")

    return render(
        request,
        "students/uploaded_files.html",
        {"uploads": uploads}
    )
'''
class StudentProfile(models.Model):

    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    bio = models.TextField(blank=True)

    def __str__(self):
        return self.student.name
'''


def logging_demo(request):

    logger.debug("Debug message")

    logger.info("User opened logging demo")

    logger.warning("This is a warning")

    logger.error("This is an error")

    return HttpResponse("Logging example completed!")    


class StudentAPIView(APIView):

    # GET: Retrieve all students
    def get(self, request):

        students = Student.objects.all()

        serializer = StudentSerializer(
            students,
            many=True
        )

        return Response(serializer.data)


    # POST: Create a new student
    def post(self, request):

        serializer = StudentSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class StudentDetailAPIView(APIView):

    # GET: Retrieve one student
    def get(self, request, pk):

        student = get_object_or_404(Student, pk=pk)

        serializer = StudentSerializer(student)

        return Response(serializer.data)


    # PUT: Complete update
    def put(self, request, pk):

        student = get_object_or_404(Student, pk=pk)

        serializer = StudentSerializer(
            student,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    # PATCH: Partial update
    def patch(self, request, pk):

        student = get_object_or_404(Student, pk=pk)

        serializer = StudentSerializer(
            student,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    # DELETE: Delete student
   
    def delete(self, request, pk):
        student = get_object_or_404(Student, pk=pk)

        student.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )


class AttendanceListCreateAPIView(generics.ListCreateAPIView):
    queryset = Attendance.objects.select_related(
        "student", "course", "marked_by"
    ).all()

    serializer_class = AttendanceSerializer


class AttendanceDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Attendance.objects.select_related(
        "student", "course", "marked_by"
    ).all()

    serializer_class = AttendanceSerializer


class MarksListCreateAPIView(generics.ListCreateAPIView):
    queryset = Marks.objects.select_related(
        "student", "course"
    ).all()

    serializer_class = MarksSerializer


class MarksDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Marks.objects.select_related(
        "student", "course"
    ).all()

    serializer_class = MarksSerializer



class StudentAttendanceReportAPIView(APIView):

    def get(self, request, student_id):

        student = get_object_or_404(
            Student,
            id=student_id
        )

        records = Attendance.objects.filter(
            student=student
        )

        summary = records.aggregate(
            total_classes=Count("id"),
            present_classes=Count(
                "id",
                filter=Q(status="PRESENT")
            ),
            absent_classes=Count(
                "id",
                filter=Q(status="ABSENT")
            ),
            late_classes=Count(
                "id",
                filter=Q(status="LATE")
            )
        )

        total = summary["total_classes"]
        attended = (
            summary["present_classes"]
            + summary["late_classes"]
        )

        percentage = (
            round((attended / total) * 100, 2)
            if total > 0 else 0
        )

        return Response({
            "student_id": student.id,
            "student_name": student.name,
            "total_classes": total,
            "present_classes": summary["present_classes"],
            "absent_classes": summary["absent_classes"],
            "late_classes": summary["late_classes"],
            "attended_classes": attended,
            "attendance_percentage": percentage
        })


class StudentMarksReportAPIView(APIView):

    def get(self, request, student_id):

        student = get_object_or_404(
            Student,
            id=student_id
        )

        marks_records = Marks.objects.filter(
            student=student
        ).select_related("course")

        total_obtained = sum(
            (record.marks_obtained for record in marks_records),
            Decimal("0.00")
        )

        total_maximum = sum(
            (record.total_marks for record in marks_records),
            Decimal("0.00")
        )

        percentage = (
            round(float(total_obtained / total_maximum * 100), 2)
            if total_maximum > 0 else 0
        )

        examinations = []

        for record in marks_records:
            examinations.append({
                "exam_name": record.exam_name,
                "course": record.course.name,
                "marks_obtained": float(record.marks_obtained),
                "total_marks": float(record.total_marks),
                "percentage": round(float(record.percentage()), 2),
                "result": record.result(),
                "exam_date": record.exam_date
            })

        return Response({
            "student_id": student.id,
            "student_name": student.name,
            "total_obtained": float(total_obtained),
            "total_maximum": float(total_maximum),
            "overall_percentage": percentage,
            "examinations": examinations
        })


class TeacherDashboardAPIView(APIView):

    def get(self, request, teacher_id):

        teacher = get_object_or_404(
            Teacher,
            id=teacher_id
        )

        students = (
            Student.objects
            .filter(teacher=teacher)
            .prefetch_related("courses")
            .annotate(
                attendance_count=Count(
                    "attendance_records",
                    distinct=True
                ),
                marks_count=Count(
                    "marks_records",
                    distinct=True
                )
            )
            .order_by("name")
        )

        student_data = []

        for student in students:
            student_data.append({
                "student_id": student.id,
                "student_name": student.name,
                "email": student.email,
                "courses": [
                    course.name for course in student.courses.all()
                ],
                "attendance_records": student.attendance_count,
                "examination_records": student.marks_count
            })

        return Response({
            "teacher_id": teacher.id,
            "teacher_name": teacher.name,
            "subject": teacher.subject,
            "total_students": len(student_data),
            "students": student_data
        })




class AdminDashboardAPIView(APIView):
    permission_classes = [IsAdminRole]
    def get(self, request):

        total_students = Student.objects.count()
        total_teachers = Teacher.objects.count()
        total_courses = Course.objects.count()

        total_attendance = Attendance.objects.count()

        present_count = Attendance.objects.filter(
            status="PRESENT"
        ).count()

        absent_count = Attendance.objects.filter(
            status="ABSENT"
        ).count()

        late_count = Attendance.objects.filter(
            status="LATE"
        ).count()

        total_exams = Marks.objects.count()

        total_marks = Marks.objects.aggregate(
            obtained=Count("id")
        )

        return Response({
            "students": {
                "total": total_students
            },

            "teachers": {
                "total": total_teachers
            },

            "courses": {
                "total": total_courses
            },

            "attendance": {
                "total_records": total_attendance,
                "present": present_count,
                "absent": absent_count,
                "late": late_count
            },

            "examinations": {
                "total_records": total_exams
            }
        })



class StudentRegistrationAPIView(generics.CreateAPIView):

    serializer_class = StudentRegistrationSerializer

    permission_classes = [AllowAny]



class TeacherRegistrationAPIView(generics.CreateAPIView):

    serializer_class = TeacherRegistrationSerializer

    permission_classes = [IsAdminUser]


class MyStudentProfileAPIView(generics.RetrieveAPIView):

    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return Student.objects.get(
            user_account__user=self.request.user
        )



class MyAttendanceReportAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        student = get_object_or_404(
            Student,
            user_account__user=request.user
        )

        attendance = Attendance.objects.filter(
            student=student
        )

        report = attendance.aggregate(
            total_classes=Count("id"),
            present_classes=Count(
                "id",
                filter=Q(status="PRESENT")
            ),
            absent_classes=Count(
                "id",
                filter=Q(status="ABSENT")
            ),
            late_classes=Count(
                "id",
                filter=Q(status="LATE")
            )
        )

        attended = (
            report["present_classes"] +
            report["late_classes"]
        )

        total = report["total_classes"]

        percentage = (
            round((attended / total) * 100, 2)
            if total > 0 else 0
        )

        report["attended_classes"] = attended
        report["attendance_percentage"] = percentage

        return Response(report)    



class MyMarksReportAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        student = get_object_or_404(
            Student,
            user_account__user=request.user
        )

        marks = Marks.objects.filter(
            student=student
        ).order_by("-exam_date")

        total_obtained = sum(
            item.marks_obtained for item in marks
        )

        total_marks = sum(
            item.total_marks for item in marks
        )

        percentage = (
            round(
                (total_obtained / total_marks) * 100,
                2
            )
            if total_marks > 0 else 0
        )

        marks_data = []

        for item in marks:
            marks_data.append({
                "exam_name": item.exam_name,
                "marks_obtained": item.marks_obtained,
                "total_marks": item.total_marks,
                "exam_date": item.exam_date,
                "percentage": item.percentage(),
                "result": item.result()
            })

        return Response({
            "student_id": student.id,
            "student_name": student.name,
            "total_marks_obtained": total_obtained,
            "maximum_marks": total_marks,
            "overall_percentage": percentage,
            "examinations": marks_data
        })    

class TeacherStudentListAPIView(generics.ListAPIView):

    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated, IsTeacherRole]

    def get_queryset(self):

        teacher = get_logged_in_teacher(
            self.request.user
        )

        return Student.objects.filter(
            teacher=teacher
        ).order_by("name")    


class TeacherAttendanceAPIView(generics.ListCreateAPIView):

    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated, IsTeacherRole]

    def get_queryset(self):

        teacher = get_logged_in_teacher(
            self.request.user
        )

        return Attendance.objects.filter(
            student__teacher=teacher
        ).select_related("student", "course")

    def perform_create(self, serializer):

        teacher = get_logged_in_teacher(
            self.request.user
        )

        student = serializer.validated_data["student"]

        if student.teacher_id != teacher.id:
            raise PermissionDenied(
                "You cannot mark attendance for this student."
            )

        serializer.save(marked_by=teacher)        

class TeacherMarksAPIView(generics.ListCreateAPIView):

    serializer_class = MarksSerializer
    permission_classes = [IsAuthenticated, IsTeacherRole]

    def get_queryset(self):

        teacher = get_logged_in_teacher(
            self.request.user
        )

        return Marks.objects.filter(
            student__teacher=teacher
        ).select_related("student", "course")

    def perform_create(self, serializer):

        teacher = get_logged_in_teacher(
            self.request.user
        )

        student = serializer.validated_data["student"]

        if student.teacher_id != teacher.id:
            raise PermissionDenied(
                "You cannot add marks for this student."
            )

        serializer.save()        

class AdminDashboardAPIView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdminRole
    ]

    def get(self, request):

        total_students = Student.objects.count()
        total_teachers = Teacher.objects.count()
        total_courses = Course.objects.count()

        attendance_stats = Attendance.objects.aggregate(
            total=Count("id"),
            present=Count(
                "id",
                filter=Q(status="PRESENT")
            ),
            absent=Count(
                "id",
                filter=Q(status="ABSENT")
            ),
            late=Count(
                "id",
                filter=Q(status="LATE")
            )
        )

        total_marks_records = Marks.objects.count()

        return Response({
            "total_students": total_students,
            "total_teachers": total_teachers,
            "total_courses": total_courses,
            "attendance": attendance_stats,
            "total_marks_records": total_marks_records
        })        