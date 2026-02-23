from django.contrib import admin
from .models import ServiceCategory, Service


# =========================
# CATEGORY ADMIN
# =========================
@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "name",
    )


# =========================
# SERVICE ADMIN
# =========================
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "category",
        "base_price",
        "warranty_days",
        "created_at",
    )

    list_filter = (
        "category",
        "created_at",
    )

    search_fields = (
        "name",
        "category__name",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = (
        "name",
    )

    list_per_page = 20

    fieldsets = (

        ("Informações do Serviço", {
            "fields": (
                "name",
                "category",
                "base_price",
                "warranty_days",
            )
        }),

        ("Sistema", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )