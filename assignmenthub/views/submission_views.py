from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from assignmenthub.forms.grading_form import GradingForm

from assignmenthub.models import Assignment, Submission, Enrolment
from assignmenthub.forms.submission_form import SubmissionForm


@login_required
def submit_assignment(request, assignment_id):
    if request.user.role != 'STUDENT':
        return redirect('dashboard')

    assignment = get_object_or_404(
        Assignment,
        pk=assignment_id,
        is_active=True,
        course__enrolments__student=request.user
    )

    submission = Submission.objects.filter(
        assignment=assignment,
        student=request.user
    ).first()

    if submission and submission.is_graded:
        messages.error(
            request,
            'This assignment has already been graded. Further submissions are not allowed.'
        )
        return redirect('my_submissions')

    if request.method == 'POST':
        form = SubmissionForm(
            request.POST,
            request.FILES,
            instance=submission
        )

        if form.is_valid():
            if not form.cleaned_data.get('submission_file') and not submission:
                form.add_error('submission_file', 'Please upload your assignment file.')
            else:
                saved_submission = form.save(commit=False)
                saved_submission.assignment = assignment
                saved_submission.student = request.user
                saved_submission.submitted_at = timezone.now()
                saved_submission.save()

                if saved_submission.is_late:
                    messages.warning(request, 'Your assignment was submitted late.')
                else:
                    messages.success(request, 'Assignment submitted successfully.')

                return redirect('my_submissions')
    else:
        form = SubmissionForm(instance=submission)

    return render(request, 'assignments/submit_assignment.html', {
        'form': form,
        'assignment': assignment,
        'submission': submission
    })


@login_required
def my_submissions(request):
    if request.user.role != 'STUDENT':
        return redirect('dashboard')

    submissions = Submission.objects.filter(
        student=request.user
    ).select_related('assignment', 'assignment__course')

    return render(request, 'assignments/my_submissions.html', {
        'submissions': submissions
    })


@login_required
def lecturer_submissions(request):
    if request.user.role != 'LECTURER':
        return redirect('dashboard')

    submissions = Submission.objects.filter(
        assignment__course__lecturer=request.user
    ).select_related('student', 'assignment', 'assignment__course')

    return render(request, 'assignments/lecturer_submissions.html', {
        'submissions': submissions
    })



@login_required
def grade_submission(request, submission_id):
    if request.user.role != 'LECTURER':
        return redirect('dashboard')

    submission = get_object_or_404(
        Submission,
        pk=submission_id,
        assignment__course__lecturer=request.user
    )

    if request.method == 'POST':
        form = GradingForm(request.POST, instance=submission)

        if form.is_valid():
            graded_submission = form.save(commit=False)
            graded_submission.graded_by = request.user
            graded_submission.graded_at = timezone.now()
            graded_submission.save()

            messages.success(request, 'Submission graded successfully.')
            return redirect('lecturer_submissions')
    else:
        form = GradingForm(instance=submission)

    return render(request, 'assignments/grade_submission.html', {
        'form': form,
        'submission': submission
    })
