
from django.db import models
from assignmenthub.models.user import User


class Course(models.Model):
    course_code = models.CharField(max_length=20, unique=True)
    course_name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    lecturer = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='teaching_courses',
        limit_choices_to={'role': 'LECTURER'}
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.course_code} - {self.course_name}"

    class Meta:
        ordering = ['course_code']
