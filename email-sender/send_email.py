
import smtplib
from email.mime.text import MIMEText

def send_email(sender, password, receiver, subject, message):
    """
    Send an email using Gmail SMTP.
    """
    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.send_message(msg)
        print("✅ Email sent successfully!")

if __name__ == "__main__":
    sender = input("Your Gmail: ")
    password = input("Your App Password: ")
    receiver = input("Receiver Email: ")
    subject = input("Subject: ")
    message = input("Message: ")

    send_email(sender, password, receiver, subject, message)
