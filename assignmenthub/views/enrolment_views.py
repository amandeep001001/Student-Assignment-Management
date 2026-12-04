
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from assignmenthub.models import Enrolment, Course
from assignmenthub.forms.enrolment_form import EnrolmentForm


@login_required
def enrol_in_course(request):
    if request.user.role != 'STUDENT':
        return redirect('dashboard')

    if request.method == 'POST':
        form = EnrolmentForm(request.POST)

        if form.is_valid():
            enrolment = form.save(commit=False)
            enrolment.student = request.user

            if Enrolment.objects.filter(
                student=request.user,
                course=enrolment.course
            ).exists():
                messages.error(request, 'You are already enrolled in this course.')
            else:
                enrolment.save()
                messages.success(request, 'Successfully enrolled in the course.')

            return redirect('my_courses')
    else:
        form = EnrolmentForm()

    return render(request, 'student/enrol_course.html', {'form': form})


@login_required
def my_courses(request):
    if request.user.role != 'STUDENT':
        return redirect('dashboard')

    enrolments = Enrolment.objects.filter(
        student=request.user
    ).select_related('course', 'course__lecturer')

    return render(
        request,
        'student/my_courses.html',
        {'enrolments': enrolments}
    )


@login_required
def lecturer_course_students(request, course_id):
    if request.user.role != 'LECTURER':
        return redirect('dashboard')

    course = get_object_or_404(
        Course,
        id=course_id,
        lecturer=request.user
    )

    enrolments = Enrolment.objects.filter(
        course=course
    ).select_related('student')

    return render(
        request,
        'lecturer/course_students.html',
        {'course': course, 'enrolments': enrolments}
    )
