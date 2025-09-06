
from rest_framework import viewsets, status, permissions
from rest_framework.response import Response
from .models import Customer, Order, RefundRequest, RefundDecision
from .serializers import CustomerSerializer, OrderSerializer, RefundRequestSerializer, RefundDecisionSerializer
from .ai_engine import make_decision
from django.utils import timezone

class RefundRequestViewSet(viewsets.ModelViewSet):
    queryset = RefundRequest.objects.all().order_by('-created_at')
    serializer_class = RefundRequestSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        customer_name = data.get('customer_name')
        if customer_name:
            customer, _ = Customer.objects.get_or_create(name=customer_name)
            data['customer'] = customer.id
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        refund = serializer.save()
        # run decision
        rule_res, ai_res, final, notes = make_decision(refund)
        rd = RefundDecision.objects.create(refund_request=refund, rule_result=rule_res, ai_result=ai_res, final=final, notes=notes)
        refund.status = 'approved' if final=='approved' else 'rejected'
        refund.save()
        out = serializer.data
        out['decision'] = RefundDecisionSerializer(rd).data
        return Response(out, status=status.HTTP_201_CREATED)

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
