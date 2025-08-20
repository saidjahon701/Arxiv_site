from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Category, Brand, Product, ProductImage
from .serializers import CategorySerializer, BrandSerializer, ProductSerializer, ProductImageSerializer
from .filters import ProductFilter
from common.pagination import DefaultPagination
from accounts.permissions import ProductPermission

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class BrandViewSet(viewsets.ModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related("category", "brand").prefetch_related("images").all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated, ProductPermission]
    filterset_class = ProductFilter
    pagination_class = DefaultPagination
    ordering_fields = ["price", "created_at", "name"]
    search_fields = ["name", "sku", "description"]

    def perform_create(self, serializer):
        instance = serializer.save(created_by=self.request.user, updated_by=self.request.user)
        # from apps.inventory.models import Stock
        # Stock.objects.get_or_create(product=instance, defaults={"quantity": 0})

    def perform_update(self, serializer):
        instance = serializer.save(updated_by=self.request.user)

    @action(detail=True, methods=["post"], url_path="images")
    def upload_image(self, request, pk=None):
        product = self.get_object()
        serializer = ProductImageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(product=product)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["delete"], url_path="images/(?P<img_id>[^/.]+)")
    def delete_image(self, request, pk=None, img_id=None):
        product = self.get_object()
        image = get_object_or_404(ProductImage, pk=img_id, product=product)
        image.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
