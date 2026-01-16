from django import forms
from django.forms import ModelForm
from website.models import Contact, Newsletter

class NameForm(forms.Form):
    name = forms.CharField(max_length=255)
    email = forms.EmailField()
    subject = forms.CharField(max_length=255)
    message = forms.CharField(widget=forms.Textarea)


class CantactForm(ModelForm):

    class Meta:
        model = Contact
        fields = '__all__'
        # fields = ["name", 'email', 'subject', 'message']

class NewsletterForm(ModelForm):

    class Meta:
        model = Newsletter
        fields = '__all__'