import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
import os

SMTP_SERVER = 'smtp.gmail.com' 
SMTP_PORT = 587                 


SENDER_EMAIL = "ranabhumi32@gmail.com" 
SENDER_PASSWORD = "ssps pyka mhvv tvuk" 

RECEIVER_EMAIL = " hr@ignitershub.com" 
EMAIL_SUBJECT = "Challenge 3 Completed (Testing)" 

MY_NAME = "Bhawna Rana"
MY_SEMESTER = "7th sem"
MY_BRANCH = "Computer Science and Engineering"
MY_ROLL_NUMBER = "730180101006"

IMAGE_PATH = r"C:\Users\Lenovo\Downloads\examples\sample.png" 
IMAGE_FILENAME = os.path.basename(IMAGE_PATH)


def create_and_send_email():
    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL
    msg['Subject'] = EMAIL_SUBJECT

    body_text = f"""
Dear Hiring Team,

I have successfully completed Challenge 3.

Here are my details:
1. Name: {MY_NAME}
2. Semester: {MY_SEMESTER}
3. Branch: {MY_BRANCH}
4. Roll Number: {MY_ROLL_NUMBER}

The required image is attached below.

Regards,
{MY_NAME}
"""
    msg.attach(MIMEText(body_text, 'plain'))

    try:
        with open(IMAGE_PATH, 'rb') as fp:
            subtype = IMAGE_FILENAME.split('.')[-1]
            img = MIMEImage(fp.read(), _subtype=subtype)
            img.add_header('Content-Disposition', 'attachment', filename=IMAGE_FILENAME)
            msg.attach(img)
            print(f"Successfully attached {IMAGE_FILENAME}.")
    except FileNotFoundError:
        print(f"Error: Attachment file not found at '{IMAGE_PATH}'. Sending email without attachment.")
    except Exception as e:
        print(f"Error attaching file: {e}. Sending email without attachment.")
    try:
        
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls() 
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
      
        text = msg.as_string()
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, text)
        server.quit()

        print("\n✅ Email sent successfully!")
        print(f"   From: {SENDER_EMAIL}")
        print(f"   To: {RECEIVER_EMAIL}")
        print(f"   Subject: {EMAIL_SUBJECT}")

    except smtplib.SMTPAuthenticationError:
        print("\n AUTHENTICATION ERROR: Login failed. Check your email and the App Password.")
        print("   If using Gmail, ensure you have generated an App Password and it is correct.")
    except Exception as e:
        print(f"\n An error occurred while sending the email: {e}")

if __name__ == "__main__":
    create_and_send_email()