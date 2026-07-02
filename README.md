# Jobhelper: Automated Cold Email Campaign

This project automates the process of sending personalized cold emails to recruiters and hiring managers. It reads contact information from a CSV file (e.g., exported from Apollo.io), personalizes a message template, and sends the emails via Gmail SMTP with an optional resume attachment.

## Features
- **Personalized Emails**: Replaces `[First Name]`, `[Company Name]`, and `[Your Role]` in the email body, and `{Company Name}` / `{Your Role}` in the subject line.
- **Automated Attachments**: Automatically attaches your resume (PDF) if provided.
- **Anti-Spam Delay**: Adds a random delay (2 to 5 minutes) between emails to prevent your account from being flagged as spam.
- **Dry Run Mode**: Allows you to test your personalization and configuration before sending real emails.

## Prerequisites
- Python 3.x
- A Gmail account
- [App Password](https://support.google.com/accounts/answer/185833?hl=en) generated for your Gmail account (regular password will not work if you have 2FA enabled).

## Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd Jobhelper
   ```

2. **Install dependencies:**
   It is recommended to use a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Environment Setup:**
   Create a `.env` file in the root directory by copying the `.env.example` file:
   ```bash
   cp .env.example .env
   ```
   Then fill in your details:
   ```env
   SENDER_EMAIL=your.email@gmail.com
   SENDER_APP_PASSWORD=your_16_character_app_password
   RESUME_PATH=./Arvind_Sawla_Resume.pdf
   ```

## Usage

1. **Prepare your Contacts CSV:**
   The script expects a file named `apollo-contacts-export.csv` in the root folder. You can use the provided `apollo-contacts-export-sample.csv` as a template and rename it:
   ```bash
   cp apollo-contacts-export-sample.csv apollo-contacts-export.csv
   ```
   The script primarily requires the following columns to function:
   - `First Name`
   - `Company Name`
   - `Email`

2. **Prepare your Email Template:**
   Edit the `email_template.txt` file with your message. You can use placeholders like `[First Name]`, `[Company Name]`, and `[Your Role]`.

3. **Update Configuration in Script:**
   Open `send_emails.py` and modify the following variables as needed:
   - `SUBJECT_LINE` (e.g., `"Exploring opportunities at {Company Name} - {Your Role}"`)
   - `YOUR_ROLE`

4. **Test with Dry Run:**
   It is highly recommended to run a dry run first to see if everything is set up correctly without actually sending anything. In `send_emails.py`, ensure:
   ```python
   DRY_RUN = True
   ```
   Run the script:
   ```bash
   python send_emails.py
   ```

5. **Send Emails:**
   Once you are satisfied with the dry run, set `DRY_RUN = False` in `send_emails.py` and run the script again.

## Disclaimer
Please ensure you comply with your email provider's terms of service and relevant anti-spam laws (like CAN-SPAM or GDPR) when sending automated emails.
