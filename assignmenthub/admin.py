
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from assignmenthub.models import User
from assignmenthub.models import Assignment
from assignmenthub.models import Course


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Information', {'fields': ('role',)}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Information', {'fields': ('role',)}),
    )

    list_display = (
        'username',
        'email',
        'role',
        'is_staff',
        'is_superuser'
    )

    list_filter = ('role', 'is_staff', 'is_superuser')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        'course_code',
        'course_name',
        'lecturer',
        'is_active',
        'created_at'
    )

    search_fields = ('course_code', 'course_name')
    list_filter = ('is_active',)


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'course',
        'due_date',
        'max_marks',
        'is_active'
    )

    search_fields = ('title', 'course__course_name')
    list_filter = ('is_active', 'due_date')