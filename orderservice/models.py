from django.db import models
from django.conf import settings
from decimal import Decimal


class OrderServiceItem(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pendente'),
        ('in_progress', 'Em Progresso'),
        ('completed', 'Concluído'),
        ('canceled', 'Cancelado'),
    ]

    number = models.AutoField(
        primary_key=True,
        verbose_name="Número da OS"
    )

    client = models.ForeignKey(
        "clients.Client",
        on_delete=models.PROTECT,
        related_name="orderservices",
        verbose_name="Cliente"
    )

    equipment = models.ForeignKey(
        "equipments.Equipment",
        on_delete=models.PROTECT,
        verbose_name="Equipamento"
    )

    technician = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        verbose_name="Técnico"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    observations = models.TextField(blank=True, null=True)

    # ========================
    # CAMPOS MANUAIS
    # ========================

    total_budget_manual = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name="Orçamento Manual"
    )

    total_final_price_manual = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name="Preço Final Manual"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Criado em:"
    )

    updated_at = models.DateTimeField(auto_now=True)

    # ========================
    # CÁLCULO AUTOMÁTICO
    # ========================

    @property
    def total_budget(self):
        if self.total_budget_manual is not None:
            return self.total_budget_manual

        total_services = sum(
            (item.budget or Decimal("0"))
            for item in self.items.all()
        )

        total_products = sum(
            (product.total_price or Decimal("0"))
            for product in self.products.all()
        )

        return total_services + total_products

    @property
    def total_final_price(self):
        """
        Soma preço final dos serviços + produtos.
        Se houver valor manual, usa ele.
        """

        if self.total_final_price_manual is not None:
            return self.total_final_price_manual

        total_services = sum(
            (item.final_price or Decimal("0"))
            for item in self.items.all()
        )

        total_products = sum(
            (product.total_price or Decimal("0"))
            for product in self.products.all()
        )

        return total_services + total_products

    def __str__(self):
        return f"OS #{self.number}"

    class Meta:
        verbose_name = "Ordem de Serviço"
        verbose_name_plural = "Ordens de Serviço"


# =========================================================
# ITENS DE SERVIÇO
# =========================================================

class OrderServiceItemDetail(models.Model):

    order_service = models.ForeignKey(
        OrderServiceItem,
        on_delete=models.CASCADE,  # alterado para CASCADE (melhor prática)
        related_name="items",
        verbose_name="Ordem de Serviço"
    )

    service = models.ForeignKey(
        "services.Service",
        on_delete=models.CASCADE,
        related_name="order_service_items",
        verbose_name="Serviço"
    )

    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name="Quantidade"
    )

    budget = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )

    final_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Criado em:"
    )

    def save(self, *args, **kwargs):

        if not self.budget:
            self.budget = self.service.base_price * self.quantity

        if not self.final_price:
            self.final_price = self.budget

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.service} - OS #{self.order_service.number}"

    class Meta:
        verbose_name = "Serviço prestado na Ordem de Serviço"
        verbose_name_plural = "Serviços Realizados na Ordem de Serviço"


# =========================================================
# PRODUTOS DA OS
# =========================================================

class OrderServiceProduct(models.Model):

    order_service = models.ForeignKey(
        OrderServiceItem,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Ordem de Serviço"
    )

    product = models.ForeignKey(
        "products.Product",
        on_delete=models.PROTECT,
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
        verbose_name="Total"
    )

    def save(self, *args, **kwargs):

        if not self.unit_price:
            self.unit_price = self.product.sale_price

        self.total_price = self.unit_price * self.quantity

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product} - OS #{self.order_service.number}"

    class Meta:
        verbose_name = "Produto utilizado na Ordem de Serviço"
        verbose_name_plural = "Produtos utilizados na Ordem de Serviço"