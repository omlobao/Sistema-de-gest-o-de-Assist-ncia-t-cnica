from django.contrib import admin
from .models import Sale, SaleItem


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 1
    readonly_fields = ("unit_price", "total_price")
    fields = ("product", "quantity", "unit_price", "total_price")


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "created_at",
        "created_by",
        "products_list",
        "total_amount",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = [SaleItemInline]

    # Define automaticamente o vendedor
    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

    # Lista produtos com quantidade
    def products_list(self, obj):
        return ", ".join(
            f"{item.product.name} ({item.quantity})"
            for item in obj.itens.all()
        )

    products_list.short_description = "Produtos"