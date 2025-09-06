
from rest_framework import serializers
from .models import Customer, Order, RefundRequest, RefundDecision

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

class RefundRequestSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(write_only=True, required=False)
    class Meta:
        model = RefundRequest
        fields = '__all__'
        read_only_fields = ('status','created_at')

class RefundDecisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RefundDecision
        fields = '__all__'
