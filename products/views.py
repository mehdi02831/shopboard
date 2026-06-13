from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category
from orders.models import Order

def dashboard(request):
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    total_revenue = sum(o.total for o in Order.objects.all())
    low_stock = Product.objects.filter(stock__lt=10).count()
    recent_orders = Order.objects.order_by('-created_at')[:5]
    low_stock_products = Product.objects.filter(stock__lt=10)

    context = {
        'total_products': total_products,
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'low_stock': low_stock,
        'recent_orders': recent_orders,
        'low_stock_products': low_stock_products,
    }
    return render(request, 'dashboard.html', context)

def product_list(request):
    products = Product.objects.select_related('category').all()
    categories = Category.objects.all()
    category_filter = request.GET.get('category')
    if category_filter:
        products = products.filter(category__id=category_filter)
    context = {'products': products, 'categories': categories}
    return render(request, 'products/list.html', context)

def product_create(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        product = Product(
            name=request.POST['name'],
            description=request.POST.get('description', ''),
            price=request.POST['price'],
            stock=request.POST['stock'],
            category_id=request.POST.get('category') or None,
        )
        if 'image' in request.FILES:
            product.image = request.FILES['image']
        product.save()
        return redirect('product_list')
    return render(request, 'products/form.html', {'categories': categories, 'action': 'Create'})

def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    categories = Category.objects.all()
    if request.method == 'POST':
        product.name = request.POST['name']
        product.description = request.POST.get('description', '')
        product.price = request.POST['price']
        product.stock = request.POST['stock']
        product.category_id = request.POST.get('category') or None
        if 'image' in request.FILES:
            product.image = request.FILES['image']
        product.save()
        return redirect('product_list')
    return render(request, 'products/form.html', {'product': product, 'categories': categories, 'action': 'Edit'})

def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'products/confirm_delete.html', {'product': product})