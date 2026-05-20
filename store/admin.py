from django.contrib import admin

from .models import Cart, CartItem, Category, NewsletterSubscriber, Order, OrderItem, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "offer_text", "stock", "available", "created_at")
    list_filter = ("available", "category", "created_at")
    search_fields = ("name", "description", "benefits", "ingredients")
    prepopulated_fields = {"slug": ("name",)}
    list_editable = ("price", "stock", "available")


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "session_key", "total_items", "subtotal", "updated_at")
    search_fields = ("user__username", "session_key")
    inlines = [CartItemInline]


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product_name", "price", "quantity")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "phone", "city", "state", "total_amount", "created_at")
    list_filter = ("state", "city", "created_at")
    search_fields = ("full_name", "phone", "address", "city", "pin_code")
    readonly_fields = ("total_amount", "created_at")
    inlines = [OrderItemInline]


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "created_at")
    search_fields = ("email",)
    list_filter = ("created_at",)
