from django.urls import reverse_lazy
from django.views.generic import CreateView

from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    mobile = forms.CharField(max_length=11, label="Mobile Number")
    class Meta:
        model = User
        fields = ('username', 'email', 'mobile','password1', 'password2')

    def clean_mobile(self):
        mobile = self.cleaned_data.get('mobile')
        if not mobile:
            return mobile
        mobile = mobile.strip()
        if not mobile.isdigit():
            raise forms.ValidationError("Mobile must contain only numbers.")
        if len(mobile) < 10 or len(mobile) > 11:
            raise forms.ValidationError("Mobile must be 10 or 11 digits.")
        if not mobile.startswith('09'):
            raise forms.ValidationError("Mobile must start with 09.")
