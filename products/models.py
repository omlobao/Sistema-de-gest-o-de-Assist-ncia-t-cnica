from django.db import models
from decimal import Decimal


class Category(models.Model):

    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name="Categoria"
    )

    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descrição"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Brand(models.Model):

    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name="Marca"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Marca"
        verbose_name_plural = "Marcas"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Supplier(models.Model):

    name = models.CharField(
        max_length=255,
        verbose_name="Fornecedor"
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Fornecedor"
        verbose_name_plural = "Fornecedores"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(models.Model):

    name = models.CharField(
        max_length=255,
        verbose_name="Nome do Produto"
    )

    internal_code = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        verbose_name="Código Interno"
    )

    barcode = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name="Código de Barras"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products",
        verbose_name="Categoria"
    )

    brand = models.ForeignKey(
        Brand,
        on_delete=models.PROTECT,
        related_name="products",
        verbose_name="Marca"
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.PROTECT,
        related_name="products",
        verbose_name="Fornecedor"
    )

    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descrição"
    )

    cost_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Preço de Custo"
    )

    sale_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Preço de Venda"
    )

    
    stock = models.IntegerField(
        default=0,
        verbose_name="Estoque Atual"
    )

    minimum_stock = models.IntegerField(
        default=1,
        verbose_name="Estoque Mínimo"
    )

    
    active = models.BooleanField(
        default=True,
        verbose_name="Ativo"
    )

    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Criado em"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Atualizado em"
    )

    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.internal_code})"

    # =========================
    # Calculo do lucro
    # =========================
    @property
    def profit(self):

        if self.sale_price is None or self.cost_price is None:
            return Decimal("0.00")

        return self.sale_price - self.cost_price

    # =========================
    # Código interno automático
    # =========================
    def save(self, *args, **kwargs):

        if not self.internal_code:

            last_product = Product.objects.order_by("id").last()

            if last_product and last_product.internal_code:
                last_number = int(last_product.internal_code.replace("P", ""))
                new_number = last_number + 1
            else:
                new_number = 1

            self.internal_code = f"P{new_number:06d}"

        super().save(*args, **kwargs)