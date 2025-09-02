from django import forms
from.models import Student
from my_application import models


class StudentForm(forms.ModelForm):

    class Meta:
        model=Student
        fields=['name','age']