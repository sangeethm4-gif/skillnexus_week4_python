import smtplib
from email.message import EmailMessage
from getpass import getpass

def send_email(receiver,subject,message):
    sender=input('Enter you Gmail address: ')
    password=getpass('Enter your gmail app password: ')

    email=EmailMessage()
    email['From']=sender
    email['To']=receiver
    email['Subject']=subject

    email.set_content(message)

    try:
        with smtplib.SMTP('smtp.gmail.com',587) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(sender,password)
            server.send_message(email)
            print('Email sent successfully')
            server.quit()

    except Exception as e:
        print('Email sending failed: ',e)

receiver=input('Enter receiver email: ')
subject=input('Enter email subject: ')
message=input('Enter your message: ')

send_email(receiver,subject,message)