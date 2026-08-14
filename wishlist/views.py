from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from products.models import Product
from .wishlist import Wishlist
from django.utils.translation import gettext as _

def wishlist_detail(request):
    wishlist = Wishlist(request)
    return render(request, 'wishlist/detail.html', {'wishlist': wishlist})

def add_to_wishlist(request, product_id):
    wishlist = Wishlist(request)
    product = get_object_or_404(Product, id=product_id)
    wishlist.add(product)
    messages.success(request, _('تمت إضافة المنتج إلى قائمة الأمنيات.'))
    
    # Redirect back to the referring page if available, else fallback
    next_url = request.META.get('HTTP_REFERER', 'products:product_list')
    return redirect(next_url)

def remove_from_wishlist(request, product_id):
    wishlist = Wishlist(request)
    product = get_object_or_404(Product, id=product_id)
    wishlist.remove(product)
    messages.info(request, _('تمت إزالة المنتج من قائمة الأمنيات.'))
    
    next_url = request.META.get('HTTP_REFERER', 'wishlist:wishlist_detail')
    return redirect(next_url)
