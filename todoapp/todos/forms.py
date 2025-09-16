from django import forms
from .models import todos
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



class AddTodoForm(forms.ModelForm):
    class Meta:
        model=todos
        fields=['todo_title','todo_discription','due_date','completed']

class UserRegistrationForms(UserCreationForm):
    email=forms.EmailField()
    class Meta:
        model=User
        fields=['username','email','password1','password2']

class UserLoginForm(forms.Form):
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter your email',
            'class': 'form-control',
        })
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter password',
            'class': 'form-control',
        })
    )
    