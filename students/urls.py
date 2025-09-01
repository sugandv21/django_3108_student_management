from django.urls import path
from django.contrib.auth import views as auth_views
from .views import (
    StudentListView, StudentDetailView, register, home,
    student_create, student_edit, student_delete,
    course_list, course_create, course_edit, course_delete,
    enroll_student
)

urlpatterns = [

     path("", home, name="home"),   
    path("students/", StudentListView.as_view(), name="student_list"),
    path("student/<int:pk>/", StudentDetailView.as_view(), name="student_detail"),
    path("student/new/", student_create, name="student_create"),
    path("student/<int:pk>/edit/", student_edit, name="student_edit"),
    path("student/<int:pk>/delete/", student_delete, name="student_delete"),

    path("courses/", course_list, name="course_list"),
    path("course/new/", course_create, name="course_create"),
    path("course/<int:pk>/edit/", course_edit, name="course_edit"),
    path("course/<int:pk>/delete/", course_delete, name="course_delete"),

    path("enroll/<int:student_id>/<int:course_id>/", enroll_student, name="enroll_student"),

    path("accounts/login/", auth_views.LoginView.as_view(template_name="students/layout/login.html"), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(template_name="students/layout/logged_out.html"), name="logout"),
    path("register/", register, name="register"),
]
