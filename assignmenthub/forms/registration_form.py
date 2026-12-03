
from django import forms
from django.contrib.auth.forms import UserCreationForm
from assignmenthub.models import User


class StudentRegistrationForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2',
        ]

    def clean_email(self):
        email = self.cleaned_data['email'].lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'An account with this email already exists.'
            )

        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.role = 'STUDENT'

        if commit:
            user.save()
            user.student_id = f'STU{user.pk:04d}'
            user.save(update_fields=['student_id'])

        return user
