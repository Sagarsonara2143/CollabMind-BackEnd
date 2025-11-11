from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_welcome_email(email, username):
    subject = 'Welcome to our website'
    message = f"Hi {username},\n\nYour CareerGenie account has been created successfully.\nLogin and start improving your career journey today!"    
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email])


