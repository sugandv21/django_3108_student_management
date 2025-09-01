from django import forms
from .models import Student, Course

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "age", "email"]

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "description"]

class SearchForm(forms.Form):
    query = forms.CharField(max_length=100, required=False, label="Search Students")
