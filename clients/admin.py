from django.contrib import admin
from .models import Client, ClientNumber, ClientAdress
from orderservice.models import OrderServiceItem
from sales.models import Sale
from django.db.models import Sum


# INLINE TELEFONES
class ClientNumberInline(admin.TabularInline):
    model = ClientNumber
    extra = 1
    max_num = 2
    fields = ("phone_type", "phone")


# INLINE ENDEREÇOS
class ClientAdressInline(admin.TabularInline):
    model = ClientAdress
    extra = 1
    fields = ("adress_type", "adress", "city", "state", "zip_code")

class ClientSalesInline(admin.TabularInline):
    model = Sale
    extra = 0
    fields = ("created_at", "total_amount", "notes")
    readonly_fields = ("created_at", "total_amount")
    can_delete = False
    show_change_link = True

class ClientOrdersInline(admin.TabularInline):
    model = OrderServiceItem
    extra = 0
    fields = ("created_at", "number", "status")
    readonly_fields = ("created_at", "number", "status")
    can_delete = False
    show_change_link = True

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "email",
        "person_type",
        "document_type",
        "document",
        "created_at",
        "last_sale_date",
        "total_spent",
        "what_bought",
        "last_orderservice",

    )

    list_display_links = (
        "id",
        "name",
        "last_orderservice",
    )

    list_filter = (
        "person_type",
        "document_type",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "document",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (

        ("Informações básicas", {
            "fields": (
                "person_type",
                "name",
                "email",
            )
        }),

        ("Documento", {
            "fields": (
                "document_type",
                "document",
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
        ClientNumberInline,
        ClientAdressInline,
        ClientSalesInline,
        ClientOrdersInline,
    ]

    def last_sale_date(self, obj):
        last_sale = obj.sales.order_by("-created_at").first()
        return last_sale.created_at if last_sale else None
    last_sale_date.short_description = "Última Compra"

    def total_spent(self, obj):
        total = obj.sales.aggregate(
        total=Sum("itens__total_price")
        )["total"] or 0
        return total

    total_spent.short_description = "Total Gasto"

    def what_bought(self, obj):
        products = set()
        for sale in obj.sales.all():
            for item in sale.itens.all():
                products.add(item.product.name)
        return ", ".join(products)
    what_bought.short_description = "Produtos Comprados"

    def last_orderservice(self, obj):
        last_os = obj.orderservices.order_by("-created_at").first()
        if last_os:
            return f"OS #{last_os.number}"
        return "-"
    last_orderservice.short_description = "Última OS"


# @admin.register(ClientNumber)
# class ClientNumberAdmin(admin.ModelAdmin):

#     list_display = (
#         "id",
#         "client",
#         "phone_type",
#         "phone",
#     )

#     search_fields = (
#         "client__name",
#         "phone",
#     )


# @admin.register(ClientAdress)
# class ClientAdressAdmin(admin.ModelAdmin):

#     list_display = (
#         "id",
#         "client",
#         "adress_type",
#         "city",
#         "state",
#     )

#     search_fields = (
#         "client__name",
#         "city",
#         "state",
#     )