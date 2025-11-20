# import smtplib
# from email.message import EmailMessage

# def send_email():
#     try:
#         msg = EmailMessage()
#         msg.set_content("This is a test email sent from your voice assistant.")
#         msg["Subject"] = "Voice Assistant Email"
#         msg["From"] = "ajithk113e@gmail.com"
#         msg["To"] = "ajajith1484@gmail.com"

#         server = smtplib.SMTP("smtp.gmail.com", 587)
#         server.starttls()
#         server.login("ajithk113e@gmail.com", "your_app_password")  # Use app password
#         server.send_message(msg)
#         server.quit()

#         print("Email sent successfully.")
    
#     except Exception as e:
#         print(f"Failed to send email: {e}")


sender = "your_email@example.com"
password = "your_app_password"
# tasks/email_sender.py

import smtplib
from email.message import EmailMessage

def send_email():
    try:
        sender = "ajithk113e@example.com"
        password = "your_app_password"

        recipient = input("Enter recipient email: ")
        subject = input("Enter subject: ")
        body = input("Enter your message: ")

        msg = EmailMessage()
        msg['From'] = sender
        msg['To'] = recipient
        msg['Subject'] = subject
        msg.set_content(body)

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(sender, password)
            smtp.send_message(msg)

        return "Email sent successfully."

    except Exception as e:
        return f"Failed to send email: {e}"

# Note:
# 1. Replace 'your_email@example.com' and 'your_app_password' with valid credentials.
# 2. You may need to enable 'Less Secure Apps' or use an App Password for Gmail.
