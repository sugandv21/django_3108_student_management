from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.views.generic import ListView, DetailView
from .models import Student, Course, Enrollment
from .forms import StudentForm, CourseForm
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count

def home(request):
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_enrollments = Enrollment.objects.count()

    latest_enrollments = Enrollment.objects.select_related("student", "course").order_by("-date")[:5]

    context = {
        "total_students": total_students,
        "total_courses": total_courses,
        "total_enrollments": total_enrollments,
        "latest_enrollments": latest_enrollments,
    }
    return render(request, "students/layout/home.html", context)

def staff_required(view_func):
    return user_passes_test(lambda u: u.is_staff)(view_func)


class StudentListView(ListView):
    model = Student
    template_name = "students/layout/student_list.html"
    context_object_name = "students"

    def get_queryset(self):
        queryset = Student.objects.all().order_by("name")
        query = self.request.GET.get("query")
        if query:
            queryset = queryset.filter(name__icontains=query)
        return queryset


class StudentDetailView(DetailView):
    model = Student
    template_name = "students/layout/student_detail.html"


@staff_required
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully!")
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "students/layout/student_form.html", {"form": form})


@staff_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully!")
            return redirect("student_detail", pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(request, "students/layout/student_form.html", {"form": form})


@staff_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully!")
        return redirect("student_list")
    return render(request, "students/layout/student_confirm_delete.html", {"student": student})


# -------------------------
# COURSES (Staff Only)
# -------------------------
@staff_required
def course_list(request):
    courses = Course.objects.all()
    return render(request, "students/layout/course_list.html", {"courses": courses})


@staff_required
def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Course added successfully!")
            return redirect("course_list")
    else:
        form = CourseForm()
    return render(request, "students/layout/course_form.html", {"form": form})


@staff_required
def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully!")
            return redirect("course_list")
    else:
        form = CourseForm(instance=course)
    return render(request, "students/layout/course_form.html", {"form": form})


@staff_required
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        course.delete()
        messages.success(request, "Course deleted successfully!")
        return redirect("course_list")
    return render(request, "students/layout/course_confirm_delete.html", {"course": course})


@staff_required
def enroll_student(request, student_id, course_id):
    student = get_object_or_404(Student, id=student_id)
    course = get_object_or_404(Course, id=course_id)
    Enrollment.objects.create(student=student, course=course)
    messages.success(request, f"{student.name} enrolled in {course.title}")
    return redirect("student_detail", pk=student_id)


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully. Please log in.")
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "students/layout/register.html", {"form": form})
