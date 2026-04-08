# tasks/email_tasks.py
from core.celery_app import celery
import time


@celery.task
def send_order_confirmation(customer_email: str, order_id: int, total_amount: float):
    """
    A background task that simulates sending an email.
    """
    print(f"\n📨 PREPARING EMAIL FOR: {customer_email}...")

    # Simulate the 3 seconds it takes to connect to a real SMTP server like Gmail
    time.sleep(3)

    # The "Fake" Email Body printed to the terminal
    email_body = f"""
    ====================================================
    TO: {customer_email}
    FROM: orders@techstore.com
    SUBJECT: Receipt for Order #{order_id}
    
    Hi there! 
    Thank you for your purchase. We have received your 
    order and charged your card ${total_amount:.2f}.
    
    Your items will ship shortly!
    ====================================================
    """

    print(email_body)
    print("✅ EMAIL SENT SUCCESSFULLY!\n")

    return "Email Sent"
