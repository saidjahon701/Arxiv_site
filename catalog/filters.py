import django_filters as df
from django.db.models import Q
from .models import Product

class ProductFilter(df.FilterSet):
    min_price = df.NumberFilter(field_name="price", lookup_expr="gte")
    max_price = df.NumberFilter(field_name="price", lookup_expr="lte")
    search = df.CharFilter(method="filter_search")

    class Meta:
        model = Product
        fields = ["category", "brand", "is_active"]

    def filter_search(self, qs, name, value):
        return qs.filter(Q(name__icontains=value) | Q(sku__icontains=value) | Q(description__icontains=value))
