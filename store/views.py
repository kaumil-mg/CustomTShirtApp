from django.shortcuts import render, redirect
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Order

def home_view(request):
    return render(request, 'home.html')

def checkout_view(request):
    if request.method == "POST":
        amount = 50000 # 500 INR in paise
        currency = "INR"
        
        # In MVP, bypass real DB order linkage if user isn't logged in to avoid FK errors
        # In prod we would enforce auth or use a session
        user = request.user if request.user.is_authenticated else None
        
        try:
            razorpay_order = settings.RAZORPAY_CLIENT.order.create(dict(amount=amount, currency=currency, payment_capture='0'))
            
            if user:
                order = Order.objects.create(
                    user=user,
                    total_price=500.00,
                    status='PENDING',
                    razorpay_order_id=razorpay_order['id']
                )
            
            context = {
                'order_id': razorpay_order['id'],
                'amount': amount,
                'currency': currency,
                'razorpay_key_id': settings.RAZORPAY_KEY_ID,
            }
            return render(request, 'store/checkout.html', context)
        except Exception as e:
            return JsonResponse({'error': str(e)})
            
    return redirect('home')

@csrf_exempt
def payment_verify_view(request):
    if request.method == "POST":
        try:
            payment_id = request.POST.get('razorpay_payment_id', '')
            razorpay_order_id = request.POST.get('razorpay_order_id', '')
            signature = request.POST.get('razorpay_signature', '')
            
            params_dict = {
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': payment_id,
                'razorpay_signature': signature
            }
            
            # verify signature
            result = settings.RAZORPAY_CLIENT.utility.verify_payment_signature(params_dict)
            if result is not None:
                # Update DB order status
                try:
                    order = Order.objects.get(razorpay_order_id=razorpay_order_id)
                    order.status = 'PAID'
                    order.razorpay_payment_id = payment_id
                    order.save()
                except Order.DoesNotExist:
                    pass # Handled for guests for now
                    
                return render(request, 'store/payment_success.html')
        except Exception as e:
            return JsonResponse({'status': 'Failed', 'error': str(e)})
            
    return JsonResponse({'status': 'Invalid Request'})
