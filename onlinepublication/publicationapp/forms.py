from django import forms
from .models import *

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'


class AdminForm(forms.ModelForm):
    class Meta:
        model = Admin
        fields = '__all__'


class NotificationsForm(forms.ModelForm):
    class Meta:
        model = Notifications
        exclude = ["date_time"]


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        exclude=['status']


from django import forms
from .models import Publication

class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = '__all__'