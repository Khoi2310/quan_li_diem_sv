from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.student_list, name='student_list'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('profile/', views.student_profile, name='student_profile'),
    path('grades/', views.student_grades, name='student_grades'),
    path('courses/', views.student_courses, name='student_courses'),
    path('attendance/', views.student_attendance, name='student_attendance'),
    path('complaints/', views.student_complaints, name='student_complaints'),
]