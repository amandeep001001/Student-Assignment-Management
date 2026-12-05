
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from assignmenthub.models import Assignment, Course
from assignmenthub.forms.assignment_form import AssignmentForm


@login_required
def assignment_list(request):
    if request.user.role == 'LECTURER':
        assignments = Assignment.objects.filter(
            course__lecturer=request.user
        ).select_related('course')
    elif request.user.role == 'STUDENT':
        assignments = Assignment.objects.filter(
            course__enrolments__student=request.user,
            is_active=True
        ).select_related('course').distinct()
    elif request.user.role == 'ADMIN':
        assignments = Assignment.objects.all().select_related('course')
    else:
        return redirect('dashboard')

    return render(request, 'assignments/assignment_list.html', {
        'assignments': assignments
    })


@login_required
def assignment_create(request):
    if request.user.role not in ['ADMIN', 'LECTURER']:
        return redirect('dashboard')

    form = AssignmentForm(request.POST or None, request.FILES or None)

    if request.user.role == 'LECTURER':
        form.fields['course'].queryset = Course.objects.filter(
            lecturer=request.user,
            is_active=True
        )
    else:
        form.fields['course'].queryset = Course.objects.filter(is_active=True)

    if request.method == 'POST' and form.is_valid():
        assignment = form.save(commit=False)
        assignment.created_by = request.user
        assignment.save()
        messages.success(request, 'Assignment created successfully.')
        return redirect('assignment_list')

    return render(request, 'assignments/assignment_form.html', {
        'form': form,
        'page_title': 'Create Assignment'
    })


@login_required
def assignment_edit(request, assignment_id):
    if request.user.role not in ['ADMIN', 'LECTURER']:
        return redirect('dashboard')

    assignment = get_object_or_404(Assignment, pk=assignment_id)

    if request.user.role == 'LECTURER' and assignment.course.lecturer != request.user:
        return redirect('assignment_list')

    form = AssignmentForm(
        request.POST or None,
        request.FILES or None,
        instance=assignment
    )

    if request.user.role == 'LECTURER':
        form.fields['course'].queryset = Course.objects.filter(
            lecturer=request.user,
            is_active=True
        )
    else:
        form.fields['course'].queryset = Course.objects.filter(is_active=True)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Assignment updated successfully.')
        return redirect('assignment_list')

    return render(request, 'assignments/assignment_form.html', {
        'form': form,
        'page_title': 'Edit Assignment'
    })


@login_required
def assignment_delete(request, assignment_id):
    if request.user.role not in ['ADMIN', 'LECTURER']:
        return redirect('dashboard')

    assignment = get_object_or_404(Assignment, pk=assignment_id)

    if request.user.role == 'LECTURER' and assignment.course.lecturer != request.user:
        return redirect('assignment_list')

    if request.method == 'POST':
        assignment.delete()
        messages.success(request, 'Assignment deleted successfully.')

    return redirect('assignment_list')
