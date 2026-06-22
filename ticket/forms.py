from django import forms
from .models import Ticket, TicketReply


class TicketForm(forms.ModelForm):
    """فرم ثبت تیکت جدید توسط کاربر"""
    class Meta:
        model = Ticket
        fields = [
            'subject', 'message', 'name', 'email', 'mobile',
            'priority'
        ]
        widgets = {
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'mobile': forms.TextInput(attrs={'class': 'form-control'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
        }


class TicketReplyForm(forms.ModelForm):
    """فرم پاسخ به تیکت (پشتیبانی از پاسخ‌های سلسله‌مراتبی)"""
    class Meta:
        model = TicketReply
        fields = ['message', 'parent']
        widgets = {
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'parent': forms.Select(attrs={'class': 'form-select'}),
        }
