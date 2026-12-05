
from django.urls import path
from assignmenthub.views.registration_views import register
from assignmenthub.views.enrolment_views import lecturer_course_students
from assignmenthub.views.submission_views import grade_submission

from assignmenthub.views.auth_views import (
    CustomLoginView,
    CustomLogoutView,
    dashboard,
    admin_dashboard,
    lecturer_dashboard,
    student_dashboard,
)

from assignmenthub.views.enrolment_views import (
    enrol_in_course,
    my_courses,
    lecturer_course_students,
)
from assignmenthub.views.course_views import (
    course_list,
    course_create,
    course_edit,
    course_delete,
)

from assignmenthub.views.assignment_views import (
    assignment_list,
    assignment_create,
    assignment_edit,
    assignment_delete
)

from assignmenthub.views.submission_views import (
    submit_assignment,
    my_submissions,
    lecturer_submissions,
    grade_submission
)




urlpatterns = [
    path('', CustomLoginView.as_view(), name='login'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('lecturer-dashboard/', lecturer_dashboard, name='lecturer_dashboard'),
    path('student-dashboard/', student_dashboard, name='student_dashboard'),
    path('register/', register, name='register'),

    path('student/enrol/', enrol_in_course, name='enrol_in_course'),
    path('student/my-courses/', my_courses, name='my_courses'),
    path(
        'lecturer/course/<int:course_id>/students/',
        lecturer_course_students,
        name='lecturer_course_students'
    ),

    path(
    'lecturer/course/<int:course_id>/students/',
    lecturer_course_students,
    name='lecturer_course_students'
    ),

    path('courses/', course_list, name='course_list'),
    path('courses/create/', course_create, name='course_create'),
    path('courses/<int:course_id>/edit/', course_edit, name='course_edit'),
    path('courses/<int:course_id>/delete/', course_delete, name='course_delete'),

    path('assignments/', assignment_list, name='assignment_list'),
    path('assignments/create/', assignment_create, name='assignment_create'),
    path('assignments/<int:assignment_id>/edit/', assignment_edit, name='assignment_edit'),
    path('assignments/<int:assignment_id>/delete/', assignment_delete, name='assignment_delete'),

    path(
        'assignments/<int:assignment_id>/submit/',
        submit_assignment,
        name='submit_assignment'
    ),
    path(
        'student/my-submissions/',
        my_submissions,
        name='my_submissions'
    ),
    path(
        'lecturer/submissions/',
        lecturer_submissions,
        name='lecturer_submissions'
    ),


    path(
    'lecturer/submissions/<int:submission_id>/grade/',
    grade_submission,
    name='grade_submission'
),
]
