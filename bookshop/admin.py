from django.contrib import admin

from .models import Book, Order, OrderItem


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "price", "created_at")
    search_fields = ("title", "author", "description")
    ordering = ("-created_at",)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    fields = ("book", "quantity")
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "status", "customer_email", "created_at")
    list_filter = ("status",)
    inlines = [OrderItemInline]
    fieldsets = (
        (
            None,
            {
                "fields": (
                    "status",
                    "customer_name",
                    "customer_email",
                    "shipping_address",
                )
            },
        ),
    )
