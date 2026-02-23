from django.contrib import admin
from .models import (
    OrderServiceItem,
    OrderServiceItemDetail,
    OrderServiceProduct,
)


# =====================================
# serviços da ordem de serviço
# =====================================

class OrderServiceItemDetailInline(admin.TabularInline):

    model = OrderServiceItemDetail

    extra = 0

    can_delete = True

    verbose_name = "Serviço"
    verbose_name_plural = "Serviços Realizados"

    fields = (
        "service",
        "quantity",
        "budget",
        "final_price",
        "created_at",
    )

    readonly_fields = (
        "created_at",
    )


# =====================================
# produtos da ordem de serviço
# =====================================

class OrderServiceProductInline(admin.TabularInline):

    model = OrderServiceProduct

    extra = 1

    can_delete = True

    verbose_name = "Produto"
    verbose_name_plural = "Produtos Utilizados"

    fields = (
        "product",
        "quantity",
        "unit_price",
        "total_price",
    )


# =====================================
# ordem de serviço
# =====================================

@admin.register(OrderServiceItem)
class OrderServiceItemAdmin(admin.ModelAdmin):

    list_display = (
        "number",
        "client",
        "equipment",
        "technician",
        "status",
        "get_total_budget",
        "get_total_final_price",
        "created_at",
    )

    list_display_links = (
        "number",
        "client",
    )

    list_filter = (
        "status",
        "created_at",
        "technician",
    )

    search_fields = (
        "number",
        "client__name",
        "equipment__name",
    )

    readonly_fields = (
        "number",
        "created_at",
        "updated_at",
        "get_total_budget",
        "get_total_final_price",
    )

    fieldsets = (

        ("Informações da Ordem de Serviço", {

            "fields": (
                "number",
                "client",
                "equipment",
                "technician",
                "status",
                "observations",
            )

        }),

        ("Valores", {

            "fields": (
                "total_budget_manual",
                "total_final_price_manual",
                "get_total_budget",
                "get_total_final_price",
            )

        }),

        ("Sistema", {

            "fields": (
                "created_at",
                "updated_at",
            )

        }),

    )

    inlines = [
        OrderServiceItemDetailInline,
        OrderServiceProductInline,
    ]

    ordering = ("-created_at",)

    list_per_page = 20


    # =====================================
    # mostrar total orçamento
    # =====================================

    def get_total_budget(self, obj):

        return obj.total_budget

    get_total_budget.short_description = "Orçamento Total"


    # =====================================
    # MOSTRAR TOTAL FINAL
    # =====================================

    def get_total_final_price(self, obj):

        return obj.total_final_price

    get_total_final_price.short_description = "Preço Final Total"


# =====================================
# ADMIN — SERVIÇOS (opcional)
# =====================================

@admin.register(OrderServiceItemDetail)
class OrderServiceItemDetailAdmin(admin.ModelAdmin):

    list_display = (
        "order_service",
        "service",
        "quantity",
        "budget",
        "final_price",
        "created_at",
    )

    search_fields = (
        "order_service__number",
        "service__name",
    )

    readonly_fields = (
        "created_at",
    )


# =====================================
# ADMIN — PRODUTOS (opcional)
# =====================================

@admin.register(OrderServiceProduct)
class OrderServiceProductAdmin(admin.ModelAdmin):

    list_display = (
        "order_service",
        "product",
        "quantity",
        "unit_price",
        "total_price",
    )

    search_fields = (
        "order_service__number",
        "product__name",
    )