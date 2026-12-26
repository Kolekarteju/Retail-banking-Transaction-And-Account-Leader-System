from django import forms
from .models import SystemSettings


class SystemSettingsForm(forms.ModelForm):

    class Meta:
        model = SystemSettings

        fields = [
            'setting_key',
            'setting_value'
        ]

        widgets = {
            'setting_key': forms.TextInput(attrs={
                'placeholder': 'Enter setting name'
            }),

            'setting_value': forms.TextInput(attrs={
                'placeholder': 'Enter setting value'
            }),
        }