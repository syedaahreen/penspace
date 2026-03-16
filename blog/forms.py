from django import forms
from .models import Post, Note

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'is_public']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter your title...',
                'class': 'form-control'
            }),
            'content': forms.Textarea(attrs={
                'placeholder': 'Write your thoughts here...',
                'class': 'form-control',
                'rows': 8
            }),
            'is_public': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Note title...',
                'class': 'form-control'
            }),
            'content': forms.Textarea(attrs={
                'placeholder': 'Write your note here...',
                'class': 'form-control',
                'rows': 6
            }),
        }