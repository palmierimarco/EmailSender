# EmailSender

This Python script allows you to send emails with attachments using a Gmail account. It uses the `smtplib` library and reads credentials from a `.env` file.

## Requirements

- Python 3.12
- pip
- Google account with app-password enabled

## Installation

1. **Clone the repository**  
   ```sh
   git clone https://github.com/yourusername/EmailSender.git
   cd EmailSender
   ```

2. **Install dependencies**  
   ```sh
   pip install -r requirements.txt
   ```

## Setup

1. **Configure credentials**  
   Copy `sample.env` to `.env` and update with your Gmail address and [Google App Password](https://support.google.com/accounts/answer/185833):
   ```
   EMAIL_ACCOUNT="your_email@gmail.com"
   EMAIL_PASSWORD="google-app-password"
   ```

2. **Edit email details**  
   In [`email_data.yaml`](email_data.yaml), update:
   - `SENDER`: sender name
   - `RECIPIENTS`: comma-separated recipient emails, es: `email_1@example.com,email_2@example.com`
   - `SUBJECT`: email subject
   - `MESSAGE`: email body
   - `ATTACHMENTS`: leave blank or list of files to attach, es: `['attachment1.txt', 'attachment2.txt']`

## Usage

Run the script:
```sh
python email_sender.py
```

## Notes

- Make sure attachments exist in the script root directory.
- You can use `.env` file or environment variables `$EMAIL_ACCOUNT` and `$EMAIL_ACCOUNT`
