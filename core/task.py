# core/tasks.py
from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_email_task(emails, message):
    """
    Envoi d'un email à plusieurs destinataires en arrière-plan.
    """
    email_list = [email.strip() for email in emails.split(",") if email.strip()]
    for email in email_list:
        send_mail(
            "What up",
            message,
            "tonemail@gmail.com",  # expéditeur
            [email],  # destinataire unique
            fail_silently=False,
        )
    return f"Email envoyé en arrière-plan à {len(email_list)} destinataire(s) !"