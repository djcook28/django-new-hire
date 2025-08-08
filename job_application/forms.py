from django import forms

class ApplicationForm(forms.Form):
    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    email = forms.EmailField()
    start_date = forms.DateField()
    current_occupation = forms.CharField(max_length=100)