from django.contrib import admin
from .models import Course, Teacher, Student
# Register your models here.


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'duration']
    list_filter = ['duration']
    search_fields = ['name']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'experience']
    list_filter = ['experience']
    search_fields = ['name', 'bio']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'phone', 'course', 'teacher', 'is_active', 'created_at']
    list_filter = ['course', 'teacher', 'is_active']
    search_fields = ['name', 'phone']

