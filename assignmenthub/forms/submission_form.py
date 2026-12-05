from django import forms
from assignmenthub.models import Submission


class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ['submission_file', 'comments']
        widgets = {
            'submission_file': forms.ClearableFileInput(
                attrs={'class': 'form-control'}
            ),
            'comments': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Add any comments about your submission'
                }
            )
        }