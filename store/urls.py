from django.urls import path
from . import views

urlpatterns = [
    path('checkout/', views.checkout_view, name='checkout'),
    path('payment/verify/', views.payment_verify_view, name='payment_verify'),
]
