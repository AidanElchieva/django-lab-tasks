from django.urls import path
from . import views

urlpatterns = [
    path('profile/', views.profile, name='profile'),
    path('admin-only/', views.admin_only, name='admin_only'),
    path('teacher-only/', views.teacher_only, name='teacher_only'),
    path('student-only/', views.student_only, name='student_only'),
]