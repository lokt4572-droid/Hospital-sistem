from .models import Patient
from django.forms import ModelForm, TextInput, NumberInput, Select

class PatientForms(ModelForm):
    class Meta:
        model = Patient
        fields = ["name", "illnes", "password", "gender"]

        widgets = {
            "name": TextInput(attrs={
                "class": "register",
                "placeholder": "name",
            }),
            "illnes": TextInput(attrs={
                "class": "register",
                "placeholder": "illness"
            }),
            "password": NumberInput(attrs={
                "class": "register",
                "placeholder": "password"
            }),
            "gender": Select(attrs={
                "class": "register"
                
            }),
        }

