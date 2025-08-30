# EmailSender

This Python script allows you to send emails with attachments using a Gmail account. It uses the `smtplib` library and reads credentials from a `.env` file.

## Requirements

- Python 3.12
- pip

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
   Account="your_email@gmail.com"
   Password="your_app_password"
   ```

2. **Edit email details**  
   In [`EmailSender.py`](EmailSender.py), update:
   - `From`: Sender name
   - `Recipients`: Comma-separated recipient emails
   - `Subject`: Email subject
   - `Message`: Email body
   - `Attachments`: List of file paths to attach

## Usage

Run the script:
```sh
python EmailSender.py
```

## Example

```python
From = "Sender Name"
Recipients = "mail1@example.com, mail2@example.com"
Subject = "Test Mail"
Message = "Mail message"
Attachments = ["attachment1.txt", "attachment2.txt"]
```

## Notes

- Make sure attachments exist in the script directory.
- The script will exit if `.env` is missing or credentials are incorrect.
