from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:pk>/', views.course_detail, name='course_detail'),
    path('add-course/', views.add_course, name='add_course'),
    path('add-teacher/', views.add_teacher, name='add_teacher'),
    path('add-lesson/', views.add_lesson, name='add_lesson'),
]
