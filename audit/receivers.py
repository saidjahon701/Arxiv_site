from django.db.models.signals import *
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from .models import AuditLog
from apps.inventory.models import Stock, PriceHistory

User = get_user_model()

def _actor_from_kwargs(kwargs):
    request = kwargs.get("request")
    if request and hasattr(request, "user") and request.user.is_authenticated:
        return request.user
    return None

def _create_log(actor, action, instance, changes=None):
    AuditLog.objects.create(
        actor=actor,
        action=action,
        entity_type=instance.__class__.__name__,
        entity_id=str(getattr(instance, "pk", "")),
        changes=changes or {},
    )

@receiver(post_save, sender=Product)
def product_saved(sender, instance, created, **kwargs):
    _create_log(getattr(instance, "updated_by", None) or getattr(instance, "created_by", None),
                "CREATE" if created else "UPDATE", instance)

@receiver(post_delete, sender=Product)
def product_deleted(sender, instance, **kwargs):
    _create_log(getattr(instance, "updated_by", None) or getattr(instance, "created_by", None),
                "DELETE", instance)

@receiver(post_save, sender=Stock)
def stock_saved(sender, instance, created, **kwargs):
    _create_log(None, "CREATE" if created else "UPDATE", instance)

@receiver(pre_save, sender=Product)
def product_price_change(sender, instance, **kwargs):
    if not instance.pk:
        return
    try:
        old = Product.objects.get(pk=instance.pk)
    except Product.DoesNotExist:
        return
    if old.price != instance.price:
        PriceHistory.objects.create(
            product=instance,
            old_price=old.price,
            new_price=instance.price,
            changed_by=getattr(instance, "updated_by", None),
        )
