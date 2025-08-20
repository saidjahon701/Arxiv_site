from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StockViewSet, PriceHistoryViewSet

router = DefaultRouter()
router.register(r'stocks', StockViewSet, basename='stock')
router.register(r'price-history', PriceHistoryViewSet, basename='pricehistory')

urlpatterns = [
    path('', include(router.urls)),
]
