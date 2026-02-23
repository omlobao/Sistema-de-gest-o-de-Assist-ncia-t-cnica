from django.contrib import admin
from .models import Equipment

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("id",
                    "type",
                    "brand", 
                    "model", 
                    "client", 
                    "created_at"
                    )
    list_filter = ("type", 
                   "brand")
    search_fields = ("model", 
                     "serial_number", 
                     "imei"
                     )
    ordering = ("-created_at",)
