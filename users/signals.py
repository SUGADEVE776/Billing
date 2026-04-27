from django.db.models.signals import post_save
from django.dispatch import receiver
from users.models import Product

@receiver(post_save, sender=Product)
def generate_product_id(sender, instance, created, **kwargs):
    if created and not instance.product_id:
        product_id = f"PROD-{instance.id:04d}"
        Product.objects.filter(id=instance.id).update(product_id=product_id)