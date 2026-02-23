from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db.models.signals import pre_delete
from django.dispatch import receiver


class Sale(models.Model):

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Data da Venda:"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Atualizado no dia:"
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="sales",
        verbose_name="Vendedor:"
    )

    client = models.ForeignKey(
        "clients.Client",
        on_delete=models.PROTECT,
        related_name="sales",
        verbose_name="Cliente:",
        blank=True,
        null=True,
    )

    notes = models.TextField(
        blank=True,
        null=True,
        verbose_name="Observações"
    )

    class Meta:
        verbose_name = "Venda"
        verbose_name_plural = "Vendas"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Venda #{self.id}"

    @property
    def total_amount(self):
        return sum(item.total_price or 0 for item in self.itens.all())

    total_amount.fget.short_description = "Valor Total"


class SaleItem(models.Model):

    sale = models.ForeignKey(
        Sale,
        on_delete=models.CASCADE,
        related_name="itens",
        verbose_name="Venda:"
    )

    product = models.ForeignKey(
        "products.Product",
        on_delete=models.PROTECT,
        related_name="sale_items",
        verbose_name="Produto"
    )

    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name="Quantidade"
    )

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name="Preço Unitário"
    )

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name="Preço Total"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Item de Venda"
        verbose_name_plural = "Itens de Venda"

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    def save(self, *args, **kwargs):

        if self.pk:
            old_item = SaleItem.objects.get(pk=self.pk)
            old_quantity = old_item.quantity
        else:
            old_quantity = 0

        if not self.unit_price:
            self.unit_price = self.product.sale_price

        self.total_price = self.unit_price * self.quantity

        quantity_difference = self.quantity - old_quantity

        if quantity_difference > 0 and self.product.stock < quantity_difference:
            raise ValidationError(
                f"Estoque insuficiente. Disponível: {self.product.stock}"
            )

        super().save(*args, **kwargs)

        if quantity_difference != 0:
            product = self.product
            product.stock -= quantity_difference
            product.save()


# =========================================
# Devolve ao estoque ao excluir item de venda
# =========================================
@receiver(pre_delete, sender=SaleItem)
def restore_stock_on_delete(sender, instance, **kwargs):

    product = instance.product
    product.stock += instance.quantity
    product.save()


# =========================================
# Devolve ao estoque ao excluir venda
# =========================================
@receiver(pre_delete, sender=Sale)
def restore_stock_on_sale_delete(sender, instance, **kwargs):

    for item in instance.itens.all():
        product = item.product
        product.stock += item.quantity
        product.save()