from django.db import models
from django.core.validators import MaxValueValidator
# Create your models here.


class Course(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.IntegerField(validators=[MaxValueValidator(50)])

    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=120)
    experience = models.IntegerField(validators=[MaxValueValidator(50)])
    bio = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name
    
class Student(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=15)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
