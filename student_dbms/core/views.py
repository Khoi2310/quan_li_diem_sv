from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.http import require_http_methods
from .models import *

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students.html', {'students': students})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('student_dashboard')
        else:
            error_message = 'Tên đăng nhập hoặc mật khẩu không chính xác'
            return render(request, 'login.html', {'error': error_message})
    
    return render(request, 'login.html')


@login_required(login_url='login')
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def student_dashboard(request):
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return render(request, 'error.html', {'error': 'Không tìm thấy hồ sơ sinh viên'})
    
    context = {
        'student': student,
    }
    return render(request, 'dashboard.html', context)


@login_required(login_url='login')
def student_profile(request):
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return render(request, 'error.html', {'error': 'Không tìm thấy hồ sơ sinh viên'})
    
    if request.method == 'POST':
        student.email = request.POST.get('email', student.email)
        student.phone = request.POST.get('phone', student.phone)
        student.address = request.POST.get('address', student.address)
        student.save()
        return redirect('student_profile')
    
    context = {'student': student}
    return render(request, 'profile.html', context)


@login_required(login_url='login')
def student_grades(request):
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return render(request, 'error.html', {'error': 'Không tìm thấy hồ sơ sinh viên'})
    
    enrollments = Enrollment.objects.filter(student=student).select_related('course', 'grade')
    total_credits = sum([e.course.credits for e in enrollments if hasattr(e, 'grade') and e.grade.is_passed])
    
    context = {
        'student': student,
        'enrollments': enrollments,
        'total_credits': total_credits,
    }
    return render(request, 'grades.html', context)


@login_required(login_url='login')
def student_courses(request):
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return render(request, 'error.html', {'error': 'Không tìm thấy hồ sơ sinh viên'})
    
    enrollments = Enrollment.objects.filter(student=student).select_related('course')
    
    context = {
        'student': student,
        'enrollments': enrollments,
    }
    return render(request, 'courses.html', context)


@login_required(login_url='login')
def student_attendance(request):
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return render(request, 'error.html', {'error': 'Không tìm thấy hồ sơ sinh viên'})
    
    enrollments = Enrollment.objects.filter(student=student)
    attendance_records = Attendance.objects.filter(enrollment__student=student).select_related('enrollment__course')
    
    # Count attendance summary
    total_sessions = attendance_records.count()
    present_count = attendance_records.filter(status='present').count()
    absent_count = attendance_records.filter(status='absent').count()
    late_count = attendance_records.filter(status='late').count()
    excused_count = attendance_records.filter(status='excused').count()
    
    context = {
        'student': student,
        'attendance_records': attendance_records,
        'total_sessions': total_sessions,
        'present_count': present_count,
        'absent_count': absent_count,
        'late_count': late_count,
        'excused_count': excused_count,
    }
    return render(request, 'attendance.html', context)


@login_required(login_url='login')
def student_complaints(request):
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return render(request, 'error.html', {'error': 'Không tìm thấy hồ sơ sinh viên'})
    
    complaints = Complaint.objects.filter(student=student)
    
    if request.method == 'POST':
        complaint_type = request.POST.get('complaint_type')
        subject = request.POST.get('subject')
        description = request.POST.get('description')
        
        Complaint.objects.create(
            student=student,
            complaint_type=complaint_type,
            subject=subject,
            description=description
        )
        return redirect('student_complaints')
    
    context = {
        'student': student,
        'complaints': complaints,
    }
    return render(request, 'complaints.html', context)