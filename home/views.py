from django.shortcuts import render
from products.models import Product


def index(request):
    """ Return the homepage with selected new arrivals. """

    new_arrivals = Product.objects.filter(
        is_new_arrival=True
    ).order_by('-id')[:3]

    context = {
        'new_arrivals': new_arrivals,
    }

    return render(request, 'home/index.html', context)