from django.contrib import admin
from .models import *

class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'name', 'class_name', 'admission_year', 'email')
    list_filter = ('class_name', 'admission_year')
    search_fields = ('student_id', 'name', 'email')

class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'semester')
    list_filter = ('semester',)
    search_fields = ('student__name', 'course__course_name')

class GradeAdmin(admin.ModelAdmin):
    list_display = ('enrollment', 'assignment_score', 'midterm_score', 'final_score', 'total_score', 'grade_letter', 'is_passed')
    readonly_fields = ('process_score', 'total_score', 'grade_letter', 'is_passed')
    search_fields = ('enrollment__student__name', 'enrollment__course__course_name')

class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('enrollment', 'date', 'status', 'reason')
    list_filter = ('status', 'date')
    search_fields = ('enrollment__student__name', 'enrollment__course__course_name')

class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('student', 'complaint_type', 'subject', 'status', 'created_date')
    list_filter = ('status', 'complaint_type', 'created_date')
    search_fields = ('student__name', 'subject', 'description')
    readonly_fields = ('created_date', 'updated_date')

admin.site.register(Student, StudentAdmin)
admin.site.register(Course)
admin.site.register(Lecturer)
admin.site.register(Enrollment, EnrollmentAdmin)
admin.site.register(Grade, GradeAdmin)
admin.site.register(Attendance, AttendanceAdmin)
admin.site.register(Complaint, ComplaintAdmin)
