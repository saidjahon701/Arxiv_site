from rest_framework import viewsets, permissions
from .models import Stock, PriceHistory
from .serializers import StockSerializer, PriceHistorySerializer
from accounts.permissions import IsAdmin

class StockViewSet(viewsets.ModelViewSet):
    queryset = Stock.objects.all().select_related("product")
    serializer_class = StockSerializer
    permission_classes = [permissions.IsAuthenticated]

class PriceHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PriceHistory.objects.all().select_related("product")
    serializer_class = PriceHistorySerializer
    permission_classes = [permissions.IsAuthenticated, IsAdmin]
