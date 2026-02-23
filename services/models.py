from django.db import models


class ServiceCategory(models.Model):
    name = models.CharField(
                    max_length=100,
                    unique=True,
                    verbose_name="Nome da Categoria")

    def __str__(self):
        return self.name   
    class Meta:
        verbose_name = "Categoria de Serviço"
        verbose_name_plural = "Categorias de Serviço"
        ordering = ["name"]


class Service(models.Model):

    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.PROTECT,
        verbose_name="Categoria"
    )

    name = models.CharField(max_length=150,
                            verbose_name="Nome do Serviço")

    base_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Preço Base"
    )

    warranty_days = models.PositiveIntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Serviço"
        verbose_name_plural = "Serviços"
        ordering = ["name"]