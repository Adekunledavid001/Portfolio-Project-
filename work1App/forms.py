from django import forms
from .models import ContactMe

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMe
        fields = ["Full_Name","Email_Address","Phone_Number","Subject","Message" ]
        widgets = {
            'Full_Name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name',
                'required': True
            }),
            'Email_Address': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your@email.com',
                'required': True
            }),
            'Phone_Number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+234 XXX XXX XXXX'
            }),
            'Subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Project Discussion',
                'required': True
            }),
            'Message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Tell me about your project or how we can collaborate...',
                'rows': 6,
                'required': True
            }),
        }

