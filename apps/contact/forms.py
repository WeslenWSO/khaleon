from django import forms

from apps.contact.models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "phone", "company", "message"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-field",
                "placeholder": "Seu nome completo",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-field",
                "placeholder": "seu@email.com",
            }),
            "phone": forms.TextInput(attrs={
                "class": "form-field",
                "placeholder": "(11) 99999-9999",
            }),
            "company": forms.TextInput(attrs={
                "class": "form-field",
                "placeholder": "Nome da empresa",
            }),
            "message": forms.Textarea(attrs={
                "class": "form-field",
                "placeholder": "Como podemos ajudar?",
                "rows": 5,
            }),
        }
        labels = {
            "name": "Nome",
            "email": "E-mail",
            "phone": "Telefone",
            "company": "Empresa",
            "message": "Mensagem",
        }
