
from django.urls import path
from assignmenthub.views.registration_views import register
from assignmenthub.views.auth_views import (
    CustomLoginView,
    CustomLogoutView,
    dashboard,
    admin_dashboard,
    lecturer_dashboard,
    student_dashboard,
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
]
