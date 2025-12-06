from django import forms
import re

class RegistrationForm(forms.Form):
    name=forms.CharField(
        max_length=50,
        required=True,
        error_messages={'required':'Name is Required'}
    )
    email=forms.EmailField(
        max_length=50,
        required=True,
        error_messages={'required':'Email is Required'}
    )
    password=forms.CharField(
        min_length=6,
        required=True,
        error_messages={'required':'Password is Required'}
    )

class UploadForm(forms.Form):
    myfile=forms.FileField()