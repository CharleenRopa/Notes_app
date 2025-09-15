from django import forms 
from . models import Notes

class NotesForm(forms.ModelForm):
    class Meta :
        model = Notes
        fields = ['notes_title','notes']
        widgets = {
            'notes_title':forms.TextInput(attrs ={'class': 'form_control'}),
            'notes' :forms.TextInput(attrs = {'class' : 'form-control'}),
        }