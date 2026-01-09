from django import forms
from django.contrib.auth.models import User
from .models import *

class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def clean_username(self):
        username = self.cleaned_data.get("username")
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Username already exists. Choose another one.")
        return username

    def clean_password(self):
        password = self.cleaned_data.get("password")

        # Basic strong password validation
        if len(password) < 8:
            raise forms.ValidationError("Password must be at least 8 characters.")
        if not any(c.isdigit() for c in password):
            raise forms.ValidationError("Password must contain at least one number.")
        if not any(c.isalpha() for c in password):
            raise forms.ValidationError("Password must contain at least one letter.")

        return password

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password")
        p2 = cleaned_data.get("confirm_password")

        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords do not match")

        return cleaned_data



class StaffRegisterForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = ["employee_id", "name", "dob", "phone", "qualification"]
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

        if not phone.isdigit():
            raise forms.ValidationError("Phone number must contain only digits.")
        if len(phone) != 10:
            raise forms.ValidationError("Phone number must be exactly 10 digits.")

        return phone


class StudentRegisterForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["roll_no", "name", "dob", "phone", "address", "course"]
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

        if not phone.isdigit():
            raise forms.ValidationError("Phone number must contain only digits.")
        if len(phone) != 10:
            raise forms.ValidationError("Phone number must be exactly 10 digits.")

        return phone


class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = '__all__'

class AssignsubjectForm(forms.ModelForm):
    class Meta:
        model = Assignsub
        fields = ['staff','subject']

class SemesterForm(forms.ModelForm):
    class Meta:
        model = Semester
        fields = ['subject','sem']

class SyllabusForm(forms.ModelForm):
    class Meta:
        model = Syllabus
        fields = ['subject','syl']

class TimetableForm(forms.ModelForm):
    class Meta:
        model = Timetable
        fields = ['semester','day','period1','period2','period3','period4','period5']

class AcademiccalenderForm(forms.ModelForm):
    class Meta:
        model = Academiccalender
        fields = '__all__'
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ['content']

class StudymaterialForm(forms.ModelForm):
    class Meta:
        model = Studymaterial
        fields = ['title', 'subject', 'material']

    def __init__(self, *args, **kwargs):
        staff = kwargs.pop('staff', None)
        super().__init__(*args, **kwargs)

        if staff:
            # Only show subjects assigned to this staff
            self.fields['subject'].queryset = Assignsub.objects.filter(staff=staff)


class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = '__all__'
        widgets = {
            'duedate': forms.DateInput(attrs={'type': 'date'}),
        }

class InmarksForm(forms.ModelForm):
    class Meta:
        model = Inmark
        fields = ['student','subject','assign1','assign2','assign3']

class ExamsheduleForm(forms.ModelForm):
    class Meta:
        model = Examshedule
        fields = '__all__'
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }


class StdperformanceForm(forms.ModelForm):
    class Meta:
        model = Stdperformance
        fields = '__all__'

class SubmitassignmentForm(forms.ModelForm):
    class Meta:
        model = Submitassignment
        fields = ["file"]

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['staff','subject','rating','comments']

class ReplyFeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['response']

