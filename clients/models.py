from django.db import models
from django.core.exceptions import ValidationError


class Client(models.Model):

    PERSON_TYPES_CHOICES = [
        ('F', 'Pessoa Física'),
        ('J', 'Pessoa Jurídica'),
    ]

    DOCUMENT_TYPES = [
        ('cpf', 'CPF'),
        ('cnpj', 'CNPJ'),
    ]

    person_type = models.CharField(
        max_length=1,
        choices=PERSON_TYPES_CHOICES,
        default='F',
        verbose_name="Tipo de Pessoa"
    )

    name = models.CharField(
        max_length=255,
        verbose_name="Nome"
    )

    email = models.EmailField(
        unique=True,
        verbose_name="Email"
    )

    document_type = models.CharField(
        max_length=4,
        choices=DOCUMENT_TYPES,
        default='cpf',
        verbose_name="Tipo de Documento"
    )

    document = models.CharField(
        max_length=18,
        unique=True,
        verbose_name="CPF/CNPJ"
    )

    adress = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="Endereço principal"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Criado em"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Atualizado em"
    )

    def __str__(self):
        return f"{self.name} - {self.document}"

    def clean(self):

        if self.document_type == 'cpf':

            if len(self.document) > 14:
                raise ValidationError({
                    "document": "CPF inválido."
                })

        if self.document_type == 'cnpj':

            if len(self.document) > 18:
                raise ValidationError({
                    "document": "CNPJ inválido."
                })
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ["name"]


class ClientNumber(models.Model):

    PHONE_TYPES = [
        ('mobile', 'Celular'),
        ('home', 'Residencial'),
        ('work', 'Comercial'),
    ]

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name='numbers',
        verbose_name="Cliente"
    )

    phone_type = models.CharField(
        max_length=20,
        choices=PHONE_TYPES,
        default='mobile',
        verbose_name="Tipo"
    )

    phone = models.CharField(
        max_length=20,
        verbose_name="Telefone"
    )

    def __str__(self):
        return f"{self.client.name} - {self.phone}"

    def clean(self):

        # Evita erro quando cliente ainda não tem PK
        if not self.client_id:
            return

        # Limite de 2 telefones
        if self.client.numbers.exclude(pk=self.pk).count() >= 2:
            raise ValidationError({
                "phone": "Um cliente pode ter no máximo 2 telefones."
            })
        
    class Meta:
        verbose_name = "Número do Cliente"
        verbose_name_plural = "Números dos Clientes"


class ClientAdress(models.Model):

    ADRESS_TYPES = [
        ('residential', 'Residencial'),
        ('commercial', 'Comercial'),
    ]

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name='adresses',
        verbose_name="Cliente"
    )

    adress_type = models.CharField(
        max_length=20,
        choices=ADRESS_TYPES,
        default='residential',
        verbose_name="Tipo"
    )

    adress = models.CharField(
        max_length=255,
        verbose_name="Endereço"
    )

    city = models.CharField(
        max_length=100,
        verbose_name="Cidade"
    )

    state = models.CharField(
        max_length=100,
        verbose_name="Estado"
    )

    zip_code = models.CharField(
        max_length=20,
        verbose_name="CEP"
    )

    def __str__(self):
        return f"{self.client.name} - {self.adress}"
    
    class Meta:
        verbose_name = "Endereço do Cliente"
        verbose_name_plural = "Endereços dos Clientes"