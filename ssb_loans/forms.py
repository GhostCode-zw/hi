from django import forms
from .models import SSBLoanCalculation

class SSBLoanCalculationForm(forms.ModelForm):
    class Meta:
        model = SSBLoanCalculation
        fields = ['amount', 'tenure']
        widgets = {
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter loan amount',
                'step': '0.01',
                'min': '1'
            }),
            'tenure': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter tenure in months',
                'min': '1',
                'max': '60'
            }),
        }
