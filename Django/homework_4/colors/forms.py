from django import forms

class ColorForm(forms.Form):
    name = forms.CharField(max_length=50)
    color = forms.CharField(max_length=30)