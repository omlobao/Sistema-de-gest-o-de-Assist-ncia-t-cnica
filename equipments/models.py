from django.db import models
from django.core.validators import RegexValidator, ValidationError

# Create your models here.
class Equipment(models.Model):
    EQUIPMENT_TYPES = [
        ('notebook', 'Notebook'),
        ('desktop', 'Desktop'),
        ('tablet', 'Tablet'),
        ('smartphone', 'Smartphone'),
        ('impressora', 'Impressora'),
        ('outro', 'Outro'),
    ]
    client = models.ForeignKey(
        "clients.Client",
        on_delete=models.CASCADE,
        related_name="equipments",
        verbose_name="Cliente"
    )
    type = models.CharField(
        max_length=20,
        choices=EQUIPMENT_TYPES,
        verbose_name="Tipo de Equipamento"
    )
    brand = models.ForeignKey(
        "products.Brand",
        on_delete=models.PROTECT,
        related_name="equipments",
        verbose_name="Marca"
    )
    model = models.CharField(
        max_length=100,
        verbose_name="Modelo"
    )
    serial_number = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="Número de Série"
    )
    imei = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        unique=True,
        validators=[RegexValidator(regex=r'^\d{15}$',
                                    message='O IMEI deve conter exatamente 15 dígitos.')],
                                    verbose_name="IMEI"
    )
    photo_before = models.ImageField(
        upload_to='equipments/photos_before/',
        blank=True,
        null=True,
        verbose_name="Foto Antes do Serviço"
    )
    photo_after = models.ImageField(
        upload_to='equipments/photos_after/',
        blank=True,
        null=True,
        verbose_name="Foto Depois do Serviço"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Equipamento"
        verbose_name_plural = "Equipamentos"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.get_type_display()} - {self.brand.name} {self.model}"
    
    def clean(self):
        if self.type in ['smartphone', 'tablet'] and not self.imei:
            raise ValidationError("O campo IMEI é obrigatório para smartphones e tablets.")
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)