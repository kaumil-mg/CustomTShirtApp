from django.contrib import admin
from .models import Product, Order, AffiliateTracking

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'base_price', 'is_active', 'created_at')
    search_fields = ('name',)
    list_filter = ('is_active',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('user__username', 'id', 'razorpay_order_id')

@admin.register(AffiliateTracking)
class AffiliateTrackingAdmin(admin.ModelAdmin):
    list_display = ('affiliate', 'clicks', 'conversions', 'total_earnings')
