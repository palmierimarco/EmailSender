"""
This script sends an email with optional attachments using the SMTP protocol.

Before running the script, make sure:
- enable "Less secure app access" in your Google account settings
- create a .env file in the same directory or environment variables
  with the following content:
EMAIL_ACCOUNT="your_email@gmail.com"
EMAIL_PASSWORD="google-app-password"

- create a email_data.yaml file in the same directory with the following content:
SENDER: str
RECIPIENTS: str or 'str1,str2,...'
SUBJECT: str
MESSAGE: str
ATTACHMENTS: list or empty
"""

import smtplib
import os
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from email.header import Header
from email.utils import formataddr
from dotenv import dotenv_values
import yaml


def load_credentials(file):
    """Load environment variables from a .env file.
    Args:
        file (str): Path to the .env file.
    Returns:
        dict: A dictionary containing the environment variables."""
    if os.getenv('EMAIL_ACCOUNT') and os.getenv('EMAIL_PASSWORD'):
        mail_account = os.getenv('EMAIL_ACCOUNT')
        mail_password = os.getenv('EMAIL_PASSWORD')
    elif os.path.exists(file):
        mail_credentials = dotenv_values(file)
        mail_account = mail_credentials.get('EMAIL_ACCOUNT')
        mail_password = mail_credentials.get('EMAIL_PASSWORD')
    else:
        print(
            'Error: .env file not found or EMAIL_ACCOUNT'
            ' and EMAIL_PASSWORD not set in environment variables.'
        )
        sys.exit(1)
    return mail_account, mail_password


def yaml_to_json(file):
    """function to convert yaml to json"""
    with open(file, 'r', encoding='utf8') as stream:
        try:
            parsed_yaml = yaml.safe_load(stream)
        except yaml.YAMLError as exc:
            print(exc)
    return parsed_yaml


class EmailSender:
    """A class to send emails with optional attachments using the SMTP protocol."""

    def __init__(self, account, password):
        self.client = smtplib.SMTP(host='smtp.gmail.com', port=587)
        self.client.starttls()
        self.client.login(account, password)

    def send_email(
        self, from_email, recipients, subject, message, attachments=None
    ):
        """Send an email with optional attachments.
        Args:
            from_email (str): The sender's email address.
            recipients (str): A comma-separated string of recipient email addresses.
            subject (str): The subject of the email.
            message (str): The body of the email.
            attachments (list, optional): A list of file to attach. Defaults None.
        """
        msg = MIMEMultipart()
        msg['From'] = formataddr(
            (str(Header(from_email, 'utf-8')), 'no_reply@gmail.com')
        )
        msg['To'] = recipients
        msg['Subject'] = subject
        msg.attach(MIMEText(message, 'plain'))

        if attachments:
            for attachment in attachments:
                with open(attachment, 'rb') as f:
                    content = f.read()
                part = MIMEApplication(content)
                part.add_header(
                    'Content-Disposition',
                    'attachment',
                    filename=os.path.basename(attachment),
                )
                msg.attach(part)

        self.client.send_message(msg)
        self.client.quit()


def main():
    """Main function to send an email."""
    account_email, account_password = load_credentials('.env')
    sender = EmailSender(account_email, account_password)

    email_data = yaml_to_json('email_data.yaml')
    email_sender = email_data.get('SENDER')
    email_recipients = email_data.get('RECIPIENTS')
    email_subject = email_data.get('SUBJECT')
    email_message = email_data.get('MESSAGE')
    email_attachments = email_data.get('ATTACHMENTS')

    sender.send_email(
        email_sender,
        email_recipients,
        email_subject,
        email_message,
        email_attachments,
    )


if __name__ == '__main__':
    main()
