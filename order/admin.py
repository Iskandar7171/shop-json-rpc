from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Order, OrderItem

@admin.register(Order)
class OrderAdmin(ImportExportModelAdmin):
    list_display = ('id', 'user', 'status', 'created_at')

admin.site.register(OrderItem)