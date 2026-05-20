from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["title", "body", "color"]
        widgets = {"body": forms.Textarea(attrs={"rows": 4}), "color": forms.TextInput(attrs={"type": "color"})}
