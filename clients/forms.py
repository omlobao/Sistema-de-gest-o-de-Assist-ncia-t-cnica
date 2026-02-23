from django import forms
from .models import Client


class ClientAdminForm(forms.ModelForm):

    class Meta:
        model = Client
        fields = '__all__'

    def clean(self):
        email = self.cleaned_data.get("email")
        if email and Client.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Este email já está em uso por outro cliente.")
        
        cleaned_data = super().clean()

        person_type = cleaned_data.get("person_type")
        cpf = cleaned_data.get("cpf")
        cnpj = cleaned_data.get("cnpj")

        if person_type == "F":

            if not cpf:
                raise forms.ValidationError("CPF é obrigatório para Pessoa Física.")

            cleaned_data["cnpj"] = None

        elif person_type == "J":

            if not cnpj:
                raise forms.ValidationError("CNPJ é obrigatório para Pessoa Jurídica.")

            cleaned_data["cpf"] = None

        return cleaned_data