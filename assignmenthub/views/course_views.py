
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from assignmenthub.models import Course, User
from assignmenthub.forms.course_form import CourseForm


@login_required
def course_list(request):
    if request.user.role not in ['ADMIN', 'LECTURER', 'STUDENT']:
        return redirect('dashboard')

    courses = Course.objects.select_related('lecturer')

    if request.user.role == 'LECTURER':
        courses = courses.filter(lecturer=request.user)
    elif request.user.role == 'STUDENT':
        courses = courses.filter(is_active=True)

    search = request.GET.get('search', '').strip()

    if search:
        courses = courses.filter(
            Q(course_code__icontains=search) |
            Q(course_name__icontains=search)
        )

    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'search': search
    })


@login_required
def course_create(request):
    if request.user.role not in ['ADMIN', 'LECTURER']:
        return redirect('dashboard')

    if request.method == 'POST':
        form = CourseForm(request.POST)

        if form.is_valid():
            course = form.save(commit=False)

            if request.user.role == 'LECTURER':
                course.lecturer = request.user
            else:
                lecturer_id = request.POST.get('lecturer')
                course.lecturer = get_object_or_404(
                    User,
                    pk=lecturer_id,
                    role='LECTURER'
                )

            course.save()
            messages.success(request, 'Course created successfully.')
            return redirect('course_list')
    else:
        form = CourseForm()

    lecturers = User.objects.filter(role='LECTURER')

    return render(request, 'courses/course_form.html', {
        'form': form,
        'lecturers': lecturers,
        'page_title': 'Create Course'
    })


@login_required
def course_edit(request, course_id):
    if request.user.role not in ['ADMIN', 'LECTURER']:
        return redirect('dashboard')

    course = get_object_or_404(Course, pk=course_id)

    if request.user.role == 'LECTURER' and course.lecturer != request.user:
        messages.error(request, 'You cannot edit this course.')
        return redirect('course_list')

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            updated_course = form.save(commit=False)

            if request.user.role == 'ADMIN':
                lecturer_id = request.POST.get('lecturer')
                updated_course.lecturer = get_object_or_404(
                    User,
                    pk=lecturer_id,
                    role='LECTURER'
                )

            updated_course.save()
            messages.success(request, 'Course updated successfully.')
            return redirect('course_list')
    else:
        form = CourseForm(instance=course)

    lecturers = User.objects.filter(role='LECTURER')

    return render(request, 'courses/course_form.html', {
        'form': form,
        'lecturers': lecturers,
        'course': course,
        'page_title': 'Edit Course'
    })


@login_required
def course_delete(request, course_id):
    if request.user.role not in ['ADMIN', 'LECTURER']:
        return redirect('dashboard')

    course = get_object_or_404(Course, pk=course_id)

    if request.user.role == 'LECTURER' and course.lecturer != request.user:
        messages.error(request, 'You cannot delete this course.')
        return redirect('course_list')

    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted successfully.')

    return redirect('course_list')
