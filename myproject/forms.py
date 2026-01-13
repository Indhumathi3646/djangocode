from django import forms
from .models import Registration

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['username', 'email', 'password']

        widgets = {
            'password': forms.PasswordInput()
        }
