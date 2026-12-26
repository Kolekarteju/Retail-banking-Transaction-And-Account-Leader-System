
from django import forms
from .models import AccountType


class AccountTypeForm(forms.ModelForm):

    class Meta:
        model = AccountType

        fields = [
            'type_name',
            'min_balance',
            'transfer_limit'
        ]

        widgets = {
            'type_name': forms.TextInput(attrs={
                'placeholder': 'Enter account type name'
            }),

            'min_balance': forms.NumberInput(attrs={
                'step': '0.01',
                'min': '0',
                'placeholder': 'Enter minimum balance'
            }),

            'transfer_limit': forms.NumberInput(attrs={
                'step': '0.01',
                'min': '0.01',
                'placeholder': 'Enter transfer limit'
            }),
        }

    def clean_type_name(self):
        type_name = self.cleaned_data['type_name'].strip()

        if not type_name:
            raise forms.ValidationError('Account type name is required.')

        return type_name

    def clean_min_balance(self):
        value = self.cleaned_data['min_balance']

        if value < 0:
            raise forms.ValidationError('Minimum balance cannot be negative.')

        return value

    def clean_transfer_limit(self):
        value = self.cleaned_data['transfer_limit']

        if value <= 0:
            raise forms.ValidationError('Transfer limit must be greater than zero.')

        return value
