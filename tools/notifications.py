import os
import random
from dotenv import load_dotenv
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

def send_email_notification(to_email, subject, body):
    """Sends an email using SendGrid."""
    try:
        api_key = os.getenv("SENDGRID_API_KEY")
        sender_email = os.getenv("SENDER_EMAIL")
        if not all([api_key, sender_email]):
            print("-> SendGrid credentials not set. Skipping email.")
            return False
            
        message = Mail(
            from_email=sender_email,
            to_emails=to_email,
            subject=subject,
            html_content=body
        )
        sg = SendGridAPIClient(api_key)
        response = sg.send(message)
        print(f"-> Email sent to {to_email}. Status code: {response.status_code}")
        return True
    except Exception as e:
        print(f"-> Error sending email: {e}")
        return False