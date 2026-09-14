from django.dispatch import receiver
from django.db.models.signals import post_save
from cart.models import Order
from payment.models import Payment
from core.tasks import send_email_task

@receiver(signal = post_save , sender = Order)
def create_initial_payment(sender , instance , created , **kwargs):
    if created:
        payment = Payment.objects.create(order = instance , amount = instance.total_price+instance.shipping_charge)


@receiver(signal = post_save , sender = Payment)
def send_mail(sender , instance , created , **kwargs):
    kwargs = {
        "email_to":[instance.order.user.email],
        "context":{
            "transaction_id":instance.transaction_id,

            "full_name":instance.order.full_name,

            "total_price":instance.amount,

            "order_id":instance.order.get_order_id,

        }
    }

    if not created and instance.status == "success":
        kwargs["subject"] = "Your payment is successfull"
        kwargs["template_name"] = "email/payment-success.html"

        send_email_task.delay(**kwargs)