'''
python SendEmailSMTP.py
'''

import smtplib
from email.message import EmailMessage

# Create email message
msg = EmailMessage()
msg['Subject'] = 'Test Automation Email'
msg['From'] = 'jaganathan.mca@gmail.com'
msg['To'] = 'jaganathan.mca@gmail.com'
msg.set_content('Hello, this is a test email sent using Python automation.')

# SMTP details (Assuming Outlook 365)
smtp_server = 'smtp.office365.com'
smtp_port = 587  # TLS

# Login and send email
try:
    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()  # Secure the connection
        server.login('jaganathan.mca@gmail.com', 'pppwwwww')
        server.send_message(msg)
        print("Email sent successfully!")
except Exception as e:
    print("Failed to send email:", e)
