
from django.db import models
from django.utils import timezone

class Customer(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True,null=True)
    created_at = models.DateTimeField(default=timezone.now)
    def __str__(self): return self.name

class Order(models.Model):
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE,related_name='orders')
    order_id = models.CharField(max_length=120)
    product_name = models.CharField(max_length=200)
    order_image = models.ImageField(upload_to='orders/', blank=True, null=True)
    order_date = models.DateTimeField(default=timezone.now)
    def __str__(self): return f"{self.order_id}"

class RefundRequest(models.Model):
    STATUS_CHOICES=[('pending','Pending'),('approved','Approved'),('rejected','Rejected')]
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE,related_name='refunds')
    order = models.ForeignKey(Order,on_delete=models.SET_NULL,null=True,blank=True)
    explanation = models.TextField()
    image = models.ImageField(upload_to='refunds/', blank=True, null=True)
    geolocation = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Refund {self.id} {self.status}"

class RefundDecision(models.Model):
    refund_request = models.OneToOneField(RefundRequest, on_delete=models.CASCADE, related_name='decision')
    rule_result = models.CharField(max_length=50)
    ai_result = models.CharField(max_length=50)
    final = models.CharField(max_length=50)
    notes = models.TextField(blank=True)
    decided_at = models.DateTimeField(auto_now_add=True)
