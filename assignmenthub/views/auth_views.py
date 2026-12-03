
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        role = self.request.user.role

        if role == 'ADMIN':
            return '/admin-dashboard/'

        if role == 'LECTURER':
            return '/lecturer-dashboard/'

        return '/student-dashboard/'


class CustomLogoutView(LogoutView):
    next_page = 'login'


@login_required
def admin_dashboard(request):
    if request.user.role != 'ADMIN':
        messages.error(request, 'You are not authorised to access this page.')
        return redirect('dashboard')

    return render(request, 'admin/dashboard.html')


@login_required
def lecturer_dashboard(request):
    if request.user.role != 'LECTURER':
        messages.error(request, 'You are not authorised to access this page.')
        return redirect('dashboard')

    return render(request, 'lecturer/dashboard.html')


@login_required
def student_dashboard(request):
    if request.user.role != 'STUDENT':
        messages.error(request, 'You are not authorised to access this page.')
        return redirect('dashboard')

    return render(request, 'student/dashboard.html')


@login_required
def dashboard(request):
    role = request.user.role

    if role == 'ADMIN':
        return redirect('admin_dashboard')

    if role == 'LECTURER':
        return redirect('lecturer_dashboard')

    return redirect('student_dashboard')
