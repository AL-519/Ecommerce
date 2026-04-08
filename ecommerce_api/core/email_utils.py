# core/email_utils.py
import smtplib
from email.message import EmailMessage
from core.config import settings


def send_real_confirmation_email(email_to: str, amount: float):
    """
    Constructs an email and sends it via SMTP.
    This function will be passed to FastAPI BackgroundTasks.
    """
    # 1. Construct the message
    msg = EmailMessage()
    msg.set_content(
        f"Hello!\n\n"
        f"Thank you for your order. We have successfully processed your payment of ${amount:.2f}.\n\n"
        f"Your items will ship shortly.\n"
        f"- The E-Commerce Team"
    )

    msg['Subject'] = 'Your Order Confirmation'
    msg['From'] = "noreply@myecommerce-api.com"
    msg['To'] = email_to

    # 2. Connect to the SMTP server and send
    try:
        # We use a 'with' block so the connection automatically closes when finished
        with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
            server.starttls()  # Secures the connection
            server.login(settings.smtp_user, settings.smtp_password)
            server.send_message(msg)

        print(f"✅ [EMAIL SUCCESS] Receipt sent securely to {email_to}")

    except Exception as e:
        # In production, you would log this error to a file or monitoring service
        print(
            f"❌ [EMAIL FAILED] Could not send to {email_to}. Error: {str(e)}")
