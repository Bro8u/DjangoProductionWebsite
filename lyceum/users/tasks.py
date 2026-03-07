from celery import shared_task
from django.core.mail import send_mail

@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True, retry_kwargs={"max_retries": 5})
def send_activation_email(self, to_email: str, activation_url: str, username: str):
    send_mail(
        subject="Активируйте ваш аккаунт",
        message=f"Привет, {username}!\nПерейдите по ссылке для активации:\n{activation_url}",
        from_email=None,
        recipient_list=[to_email],
        fail_silently=False,
    )