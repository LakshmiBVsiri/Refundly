
# payment_stubs.py - demo/test-mode integrations
import os
def razorpay_refund(payment_id, amount):
    # In production: call Razorpay SDK with API keys. Here we simulate.
    test_key = os.getenv('RAZORPAY_API_KEY', 'rzp_test_placeholder')
    print(f'[Razorpay Stub] Refund {amount} for payment {payment_id} using key {test_key}')
    return {'status':'success','id':'rzp_refund_sim_123'}

def stripe_refund(payment_intent_id, amount):
    test_key = os.getenv('STRIPE_SECRET_KEY', 'sk_test_placeholder')
    print(f'[Stripe Stub] Refund {amount} for payment_intent {payment_intent_id} using key {test_key}')
    return {'status':'success','id':'stripe_refund_sim_123'}
