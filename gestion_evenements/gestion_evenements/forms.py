from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Event, Registration, StudentProfile, AdminProfile

# Formulaire de création utilisateur
class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'password1', 'password2']


# Formulaire profil étudiant
class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ['phone', 'address', 'department', 'student_id', 'level']


# Formulaire profil admin
class AdminProfileForm(forms.ModelForm):
    class Meta:
        model = AdminProfile
        fields = ['phone', 'address', 'department', 'admin_id', 'position']


# Formulaire événement
class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'location']


# Formulaire d’inscription à un événement
class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['event']
