# core/views.py
from django.core.mail import send_mail
from django.shortcuts import render
from django.http import JsonResponse
from .task import send_email_task

def send_email_view(request):
    if request.method == "POST":
        emails_raw = request.POST.get("emails")
        message = request.POST.get("message")

        # Récupérer plusieurs emails séparés par des virgules
        send_email_task.delay(emails_raw, message)

        return JsonResponse({
            "status": "success",
            "message": "Email en cours d'envoi en arrière-plan..."
        })

    return render(request, "core/index.html")

# Create your views here.
