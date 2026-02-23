from django.contrib import admin
from .models import Product, Category, Brand, Supplier


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "phone", "created_at")
    search_fields = ("name", "email")
    ordering = ("name",)



@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "internal_code",
        "name",
        "category",
        "brand",
        "supplier",
        "sale_price",
        "stock",
        "minimum_stock",
        "stock_status",
        "active",
    )

    list_filter = (
        "category",
        "brand",
        "supplier",
        "active",
        "created_at",
    )

    search_fields = (
        "name",
        "internal_code",
        "barcode",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
        "profit_display",
        "internal_code",
    )

    fieldsets = (

        ("Informações Básicas", {
            "fields": (
                "name",
                "internal_code",
                "barcode",
                "category",
                "brand",
                "supplier",
            )
        }),

        ("Preços", {
            "fields": (
                "cost_price",
                "sale_price",
                "profit_display",
            )
        }),

        ("Estoque", {
            "fields": (
                "stock",
                "minimum_stock",
            )
        }),

        ("Status", {
            "fields": (
                "active",
            )
        }),

        ("Sistema", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    # Mostrar lucro no admin
    def profit_display(self, obj):
        return obj.profit
    profit_display.short_description = "Lucro"

    # Mostrar status de estoque
    def stock_status(self, obj):
        if obj.stock <= obj.minimum_stock:
            return "⚠ Sem estoque"
        return "✅ Estoque Disponível"
    stock_status.short_description = "Status Estoque"