from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, EmailValidator

class Student(models.Model):
    STATUS_CHOICES = [
        ('enrolled', 'Enrolled'),
        ('dropped', 'Dropped'),
        ('completed', 'Completed'),
    ]

    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True, validators=[EmailValidator()])
    course = models.CharField(max_length=150)
    marks = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='enrolled')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
