from django import forms


class QRCodeForm(forms.Form):
    name = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Name your QR Code'
        })
    )
    content = forms.CharField(
        label='Content',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter text or URL to encode',
            'rows': 3
        }),
        required=True
    )
    is_url = forms.BooleanField(
        label='Treat as URL',
        required=False,
        initial=True,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input',
            'onchange': 'toggleUrlValidation(this)'
        })
    )