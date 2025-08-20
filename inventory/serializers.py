from rest_framework import serializers
from .models import Stock, PriceHistory

class StockSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stock
        fields = ["id", "product", "quantity", "updated_at"]

class PriceHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = PriceHistory
        fields = ["id", "product", "old_price", "new_price", "changed_by", "changed_at"]
        read_only_fields = ["changed_by", "changed_at"]
