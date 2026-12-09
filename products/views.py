from django.db.models import Q, F
from django.shortcuts import render, get_object_or_404
from .models import Product, Category


def all_products(request):
    """Display products with search, category, sale and sorting filters."""

    products = Product.objects.all()
    categories = Category.objects.all().order_by('friendly_name')

    sale_only = request.GET.get('sale')

    if sale_only == 'true':
        products = products.filter(
            sale_price__isnull=False,
            sale_price__lt=F('price')
        )

    query = request.GET.get('q')

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    category = request.GET.get('category')

    if category:
        selected_categories = [
            name.strip()
            for name in category.split(',')
            if name.strip()
        ]

        products = products.filter(
            category__name__in=selected_categories
        )

    sort = request.GET.get('sort', 'price')

    if sort == 'rating':
        products = products.order_by('-rating')
    elif sort == 'category':
        products = products.order_by('category__name')
    elif sort == 'name':
        products = products.order_by('name')
    else:
        products = products.order_by('price')

    context = {
        'products': products,
        'categories': categories,
    }

    return render(request, 'products/products.html', context)


def product_detail(request, product_id):
    """Display an individual product."""

    product = get_object_or_404(Product, pk=product_id)

    context = {
        'product': product,
    }

    return render(request, 'products/product_detail.html', context)