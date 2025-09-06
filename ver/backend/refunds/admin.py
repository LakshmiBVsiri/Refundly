
from django.contrib import admin
from .models import Customer, Order, RefundRequest, RefundDecision

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id','name','email','created_at')
    search_fields = ('name','email')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','order_id','product_name','customer','order_date')
    search_fields = ('order_id','product_name')

@admin.register(RefundRequest)
class RefundRequestAdmin(admin.ModelAdmin):
    list_display = ('id','customer','order','status','created_at')
    list_filter = ('status','created_at')
    search_fields = ('customer__name','order__order_id','explanation')

@admin.register(RefundDecision)
class RefundDecisionAdmin(admin.ModelAdmin):
    list_display = ('id','refund_request','final','decided_at')
    search_fields = ('refund_request__id','final')
