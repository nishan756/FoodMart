from celery import shared_task
from .services.email import EmailService
from typing import Any

@shared_task
def send_email_task(
    subject: str,
    email_to: list[str],
    body: str = "",
    template_name: str | None = None,
    attachments: list[str] | None = None,
    context: dict[str, Any] | None = None,
    email_from: str | None = None,
):

    return EmailService.send_email(subject , email_to , body , template_name , attachments , context , email_from)

    