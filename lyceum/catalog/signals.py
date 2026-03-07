from django.core.cache import cache
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from .models import Item, Category, Tag

def invalidate_catalog_cache():
    cache.delete("catalog:item_list:v1")

@receiver(post_save, sender=Item)
@receiver(post_delete, sender=Item)
@receiver(post_save, sender=Category)
@receiver(post_delete, sender=Category)
@receiver(post_save, sender=Tag)
@receiver(post_delete, sender=Tag)
def on_catalog_change(*args, **kwargs):
    invalidate_catalog_cache()