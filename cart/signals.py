from django.db.models.signals import post_save
from django.contrib.auth import get_user_model
from cart.models import Cart , Order
from django.dispatch import receiver
from core.tasks import send_email_task

User = get_user_model()

@receiver(signal = post_save , sender = User)
def create_cart(sender , instance , created , **kwargs):

    if created:
        return Cart.objects.create(user = instance)


@receiver(signal = post_save , sender = Order)
def send_email(sender , instance , created , **kwargs):

    kwargs = {
        "email_to":[instance.user.email],
        "context":{
            "full_name":instance.full_name,
            
            "order_id":instance.get_order_id,

            "full_name":instance.full_name,

            "total_price":int(instance.total_price) + int(instance.shipping_charge),

            "created_at":instance.created_at,
        }
    }

    if created:
        kwargs["subject"] = "Thanks for your order."
        kwargs["template_name"] = "email/order-completed.html"
        send_email_task.delay(**kwargs)

    else:
        if instance.status == "shipped":
            kwargs["subject"] = "Your order has reached."
            kwargs["template_name"] = "email/order-shipped.html"
            send_email_task.delay(**kwargs)