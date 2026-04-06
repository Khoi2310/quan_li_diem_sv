from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Student(models.Model):
    ACADEMIC_YEAR_CHOICES = [(i, str(i)) for i in range(2020, 2030)]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    student_id = models.CharField(max_length=20, unique=True, null=True, blank=True)
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    class_name = models.CharField(max_length=50)
    major = models.CharField(max_length=100, blank=True)
    admission_year = models.IntegerField(choices=ACADEMIC_YEAR_CHOICES, default=2024)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        if self.student_id:
            return f"{self.student_id} - {self.name}"
        return self.name


class Course(models.Model):
    course_name = models.CharField(max_length=100)
    credits = models.IntegerField()

    def __str__(self):
        return self.course_name


class Lecturer(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    semester = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.student.name} - {self.course.course_name} ({self.semester})"

    class Meta:
        ordering = ['-semester']


class Grade(models.Model):
    enrollment = models.OneToOneField(Enrollment, on_delete=models.CASCADE, related_name='grade')
    assignment_score = models.FloatField(default=0, validators=[MinValueValidator(0), MaxValueValidator(10)])
    midterm_score = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(10)])
    final_score = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(10)])
    process_score = models.FloatField(default=0)  # assignment + midterm average
    total_score = models.FloatField()
    grade_letter = models.CharField(max_length=2, blank=True)  # A, B, C, D, F
    is_passed = models.BooleanField(default=False)

    def __str__(self):
        return f"Grade for {self.enrollment}"

    def save(self, *args, **kwargs):
        # Calculate process score (40% weight)
        self.process_score = (self.assignment_score + self.midterm_score) / 2
        # Calculate total score (process 40% + final 60%)
        self.total_score = (self.process_score * 0.4 + self.final_score * 0.6)
        # Determine grade letter
        if self.total_score >= 8.5:
            self.grade_letter = 'A'
        elif self.total_score >= 7.0:
            self.grade_letter = 'B'
        elif self.total_score >= 5.5:
            self.grade_letter = 'C'
        elif self.total_score >= 4.0:
            self.grade_letter = 'D'
        else:
            self.grade_letter = 'F'
        
        self.is_passed = self.total_score >= 4.0
        super().save(*args, **kwargs)


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Có mặt'),
        ('absent', 'Vắng'),
        ('late', 'Đi trễ'),
        ('excused', 'Nghỉ có phép'),
    ]
    
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    reason = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-date']
        unique_together = ['enrollment', 'date']
    
    def __str__(self):
        return f"{self.enrollment} - {self.date} ({self.status})"


class Complaint(models.Model):
    STATUS_CHOICES = [
        ('submitted', 'Đã gửi'),
        ('in_review', 'Đang xem xét'),
        ('resolved', 'Đã xử lý'),
        ('rejected', 'Bị từ chối'),
    ]
    
    COMPLAINT_TYPES = [
        ('grade_appeal', 'Phúc khảo điểm'),
        ('feedback', 'Phản hồi'),
        ('other', 'Khác'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='complaints')
    complaint_type = models.CharField(max_length=20, choices=COMPLAINT_TYPES)
    subject = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    response = models.TextField(blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    resolved_date = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_date']
    
    def __str__(self):
        return f"{self.student} - {self.get_complaint_type_display()}"