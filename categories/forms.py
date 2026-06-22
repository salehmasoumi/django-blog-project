from django import forms
from .models import Category


class CategoryForm(forms.ModelForm):
    """فرم ایجاد و ویرایش دسته‌بندی"""
    class Meta:
        model = Category
        fields = [
            'name', 'description', 'parent',
            'icon', 'thumbnail', 'order', 'is_active'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'parent': forms.Select(attrs={'class': 'form-select'}),
            'icon': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'thumbnail': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
