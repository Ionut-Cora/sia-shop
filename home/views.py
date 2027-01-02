from django.shortcuts import render
from django.db.models import F
from products.models import Product


def index(request):
    """ Return the homepage with new arrivals and latest offers. """

    new_arrivals = Product.objects.filter(
        is_new_arrival=True
    ).order_by('-id')[:3]

    latest_offers = Product.objects.filter(
        sale_price__isnull=False,
        sale_price__lt=F('price')
    ).order_by('-id')[:4]

    context = {
        'new_arrivals': new_arrivals,
        'latest_offers': latest_offers,
    }

    return render(request, 'home/index.html', context)
