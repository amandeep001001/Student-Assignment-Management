
from django.db import models
from assignmenthub.models.course import Course
from assignmenthub.models.user import User


class Assignment(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='assignments'
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    instruction_file = models.FileField(
        upload_to='assignment_instructions/',
        blank=True,
        null=True
    )
    due_date = models.DateTimeField()
    max_marks = models.PositiveIntegerField(default=100)
    created_by = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='created_assignments'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['due_date']

    def __str__(self):
        return self.title
