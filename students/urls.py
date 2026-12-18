from django.contrib import admin
from django.urls import path, include
from . import views



urlpatterns = [

    path("", views.dashboard, name="dashboard"),

    path("students/", views.student_list, name="student_list"),

    path("students/add/", views.student_create, name="student_create"),

    path(
        "students/<int:student_id>/",
        views.student_detail,
        name="student_detail"
    ),

    path(
        "students/<int:student_id>/edit/",
        views.student_update,
        name="student_update"
    ),

    path(
        "students/<int:student_id>/delete/",
        views.student_delete,
        name="student_delete"
    ),

    path(
      "advanced-dashboard/",
       views.advanced_dashboard,
       name="advanced_dashboard"
    ),

    path(
      "contact/",
       views.contact_view,
       name="contact"
    ),

    path(
      "students/<int:student_id>/edit-form/",
       views.student_edit,
       name="student_edit_form"
    ),

 
   

    path(
      "register/",
       views.register_view,
       name="register"
    ),

    path("session/create/", views.create_session, name="create_session"),
    path("session/read/", views.read_session, name="read_session"),
    path("session/update/", views.update_session, name="update_session"),
    path("session/delete-key/", views.delete_session_key, name="delete_session_key"),
    path("session/delete/", views.delete_session, name="delete_session"),
    path("session/expiry/", views.set_session_expiry, name="set_session_expiry"),


    path("cookie/create/", views.create_cookie, name="create_cookie"),
    path("cookie/read/", views.read_cookie, name="read_cookie"),
    path("cookie/update/", views.update_cookie, name="update_cookie"),
    path("cookie/delete/", views.delete_cookie, name="delete_cookie"),

    path("all-messages/", views.all_messages, name="all_messages"),


    path(
    "upload/",
    views.upload_student_file,
    name="upload_student_file"
    ),

    path(
    "uploaded-files/",
    views.uploaded_files,
    name="uploaded_files"
    ),

    path(
    "logging-demo/",
    views.logging_demo,
    name="logging_demo"
    ),

    path(
        "api/students/",
        views.StudentAPIView.as_view(),
        name="student-api"
    ),

    path(
        "api/students/<int:pk>/",
        views.StudentDetailAPIView.as_view(),
        name="student-detail-api"
    ),


  path(
    "api/attendance/",
    views.AttendanceListCreateAPIView.as_view(),
    name="attendance-api"
  ),

  path(
    "api/attendance/<int:pk>/",
    views.AttendanceDetailAPIView.as_view(),
    name="attendance-detail-api"
  ),

  path(
    "api/marks/",
    views.MarksListCreateAPIView.as_view(),
    name="marks-api"
  ),

  path(
    "api/marks/<int:pk>/",
    views.MarksDetailAPIView.as_view(),
    name="marks-detail-api"
  ),

  path(
    "api/students/<int:student_id>/attendance-report/",
    views.StudentAttendanceReportAPIView.as_view(),
    name="student-attendance-report"
  ),

  path(
    "api/students/<int:student_id>/marks-report/",
    views.StudentMarksReportAPIView.as_view(),
    name="student-marks-report"
  ),

  path(
    "api/teachers/<int:teacher_id>/dashboard/",
    views.TeacherDashboardAPIView.as_view(),
    name="teacher-dashboard-api"
  ),

  path(
    "api/admin-dashboard/",
    views.AdminDashboardAPIView.as_view(),
    name="admin-dashboard-api"
  ),

  path(
    "api/register/",
    views.StudentRegistrationAPIView.as_view(),
    name="student-registration"
  ),

  path(
    "api/teachers/register/",
    views.TeacherRegistrationAPIView.as_view(),
    name="teacher-registration"
  ),

  path(
    "api/my-profile/",
    views.MyStudentProfileAPIView.as_view(),
    name="my-student-profile"
  ),

  path(
    "api/my-attendance/",
    views.MyAttendanceReportAPIView.as_view(),
    name="my-attendance"
   ),

  path(
    "api/my-marks/",
    views.MyMarksReportAPIView.as_view(),
    name="my-marks"
   ),

   path(
    "api/teacher/my-students/",
    views.TeacherStudentListAPIView.as_view(),
    name="teacher-my-students"
   ),

  path(
    "api/teacher/attendance/",
    views.TeacherAttendanceAPIView.as_view(),
    name="teacher-attendance"
  ),

  path(
    "api/teacher/marks/",
    views.TeacherMarksAPIView.as_view(),
    name="teacher-marks"
  ),

  path(
    "api/admin-dashboard/",
    views.AdminDashboardAPIView.as_view(),
    name="admin-dashboard"
  ),
]


