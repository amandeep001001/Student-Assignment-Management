
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from assignmenthub.forms.registration_form import StudentRegistrationForm


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            messages.success(
                request,
                'Your student account has been created. Please log in.'
            )
            return redirect('login')
    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )
