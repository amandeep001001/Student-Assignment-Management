
from django import forms
from assignmenthub.models import Submission


class GradingForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ['marks_awarded', 'feedback']
        widgets = {
            'marks_awarded': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            }),
            'feedback': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Enter feedback for the student'
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['marks_awarded'].required = True

    def clean_marks_awarded(self):
        marks = self.cleaned_data['marks_awarded']

        if marks > self.instance.assignment.max_marks:
            raise forms.ValidationError(
                f"Marks cannot exceed {self.instance.assignment.max_marks}."
            )

        return marks
