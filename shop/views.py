from .utils import send_order_confirmation
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import Category, Product, Order, OrderItem, Coupon
from .cart import Cart
from .forms import OrderCreateForm, CouponApplyForm
import json
from django.utils import timezone

def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    # Пагинация
    paginator = Paginator(products, 12)  # 12 товаров на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'shop/product/list.html', {
        'category': category,
        'categories': categories,
        'page_obj': page_obj,
    })

def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    return render(request, 'shop/product/detail.html', {
        'product': product
    })

def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        cart.add(product=product, quantity=quantity, override_quantity=True)
        messages.success(request, f'Товар "{product.name}" добавлен в корзину!')
    
    return redirect('shop:cart_detail')

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.success(request, f'Товар "{product.name}" удален из корзины!')
    return redirect('shop:cart_detail')

def cart_detail(request):
    cart = Cart(request)
    coupon_form = CouponApplyForm()
    return render(request, 'shop/cart/detail.html', {
        'cart': cart,
        'coupon_form': coupon_form
    })

def order_create(request):
    cart = Cart(request)
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if cart.coupon:
                order.coupon = cart.coupon
                order.discount = cart.coupon.discount
            order.save()
            
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            # Отправляем письмо с подтверждением
            try:
                send_order_confirmation(order)
                messages.success(request, 'Заказ успешно создан! Письмо с подтверждением отправлено.')
            except Exception as e:
                messages.warning(request, 'Заказ создан, но возникла ошибка при отправке письма.')
            
            cart.clear()
            return redirect('shop:order_created', order_id=order.id)
    else:
        form = OrderCreateForm()
    
    return render(request, 'shop/order/create.html', {
        'cart': cart,
        'form': form
    })

def apply_coupon(request):
    now = timezone.now()
    form = CouponApplyForm(request.POST)
    if form.is_valid():
        code = form.cleaned_data['code']
        try:
            coupon = Coupon.objects.get(code__iexact=code,
                                      valid_from__lte=now,
                                      valid_to__gte=now,
                                      active=True)
            request.session['coupon_id'] = coupon.id
            messages.success(request, f'Купон "{coupon.code}" применен! Скидка: {coupon.discount}%')
        except Coupon.DoesNotExist:
            request.session['coupon_id'] = None
            messages.error(request, 'Недействительный купон.')
    return redirect('shop:cart_detail')


def order_created(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'shop/order/created.html', {'order': order})