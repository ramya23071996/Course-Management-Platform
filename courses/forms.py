from django import forms
from .models import Course, Teacher, Lesson

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'

class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = '__all__'
