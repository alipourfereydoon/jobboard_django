from django import forms
from .models import Job

class JobSearchForm(forms.Form):
    q = forms.CharField(label="عنوان شغل یا شرکت", required=False, widget=forms.TextInput(attrs={"placeholder": "مثلاً طراح رابط کاربری"}))
    location = forms.CharField(label="شهر", required=False, widget=forms.TextInput(attrs={"placeholder": "مثلاً تهران"}))
    employment_type = forms.ChoiceField(label="نوع همکاری", required=False, choices=[("", "همه انواع")]+list(Job.EmploymentType.choices))
