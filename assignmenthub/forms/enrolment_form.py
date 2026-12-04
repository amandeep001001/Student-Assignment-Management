
from django import forms
from assignmenthub.models import Enrolment, Course


class EnrolmentForm(forms.ModelForm):
    class Meta:
        model = Enrolment
        fields = ['course']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['course'].queryset = Course.objects.filter(
            is_active=True
        )
