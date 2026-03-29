from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from .models import CustomUser
from store.models import AffiliateTracking

def affiliate_link_view(request, ref_code):
    try:
        affiliate = CustomUser.objects.get(affiliate_code=ref_code)
        stats, created = AffiliateTracking.objects.get_or_create(affiliate=affiliate)
        stats.clicks += 1
        stats.save()
        
        response = redirect('home')
        response.set_cookie('affiliate_ref', ref_code, max_age=86400*30)
        return response
    except CustomUser.DoesNotExist:
        return redirect('home')

@login_required
def dashboard_view(request):
    orders = request.user.orders.all().order_by('-created_at')
    designs = request.user.designs.all().order_by('-created_at')
    affiliate_stats = request.user.affiliate_stats.first()
    
    context = {
        'orders': orders,
        'designs': designs,
        'affiliate_stats': affiliate_stats,
    }
    return render(request, 'users/dashboard.html', context)
