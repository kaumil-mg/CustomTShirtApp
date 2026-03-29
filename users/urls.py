from django.urls import path
from . import views

urlpatterns = [
    path('ref/<str:ref_code>/', views.affiliate_link_view, name='affiliate_ref'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
]
