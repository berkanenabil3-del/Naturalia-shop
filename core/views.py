from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def home(request):
    return render(request, 'core/home.html')

def about(request):
    return render(request, 'core/about.html')

def contact_us(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم إرسال رسالتك بنجاح! سنتواصل معك قريباً.')
            return redirect('core:contact')
    else:
        form = ContactForm()
    
    return render(request, 'core/contact.html', {'form': form})

from django.contrib.auth.decorators import user_passes_test
from django.db.models import Sum
from django.utils import timezone
from orders.models import Order, OrderItem
import datetime
import json

@user_passes_test(lambda u: u.is_superuser)
def sales_dashboard(request):
    # Total stats
    total_orders = Order.objects.count()
    total_revenue = sum(order.get_total_cost() for order in Order.objects.all())
    recent_orders = Order.objects.order_by('-created')[:5]

    # Sales by day (last 7 days)
    today = timezone.now().date()
    dates = []
    revenues = []
    for i in range(6, -1, -1):
        d = today - datetime.timedelta(days=i)
        dates.append(d.strftime('%Y-%m-%d'))
        daily_orders = Order.objects.filter(created__date=d)
        daily_revenue = sum(o.get_total_cost() for o in daily_orders)
        revenues.append(float(daily_revenue))

    context = {
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders,
        'chart_dates': json.dumps(dates),
        'chart_revenues': json.dumps(revenues),
    }
    return render(request, 'core/dashboard.html', context)
