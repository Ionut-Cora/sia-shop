from django.contrib import admin
from .models import Category, Product


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'friendly_name')


class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'sku',
        'price',
        'sale_price',
        'category',
        'is_new_arrival',
    )

    list_filter = (
        'category',
        'is_new_arrival',
    )

    list_editable = ('is_new_arrival',)

    search_fields = ('name', 'sku')

    ordering = ('name',)


admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)