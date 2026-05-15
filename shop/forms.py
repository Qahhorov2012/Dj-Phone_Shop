from django import forms
from .models import Phone, Category

class PhoneForm(forms.ModelForm):
    class Meta:
        model = Phone
        fields = '__all__'

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
