from django import forms
import re

class PessoaForm(forms.Form):
    nome = forms.CharField(
        label="Nome",
        max_length=100,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Digite seu nome"
        })
    )

    cpf = forms.CharField(
        label="CPF",
        max_length=14,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "000.000.000-00"
        })
    )

    def clean_cpf(self):
        cpf = self.cleaned_data["cpf"]

        # Remove pontos e traço
        cpf = re.sub(r'[^0-9]', '', cpf)

        if len(cpf) != 11:
            raise forms.ValidationError("CPF inválido.")

        return cpf