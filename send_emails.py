import os
import smtplib
import time
import random
from email.message import EmailMessage
from email.mime.application import MIMEApplication
from os.path import basename
import pandas as pd
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_APP_PASSWORD")
RESUME_PATH = os.getenv("RESUME_PATH", "./resume.pdf")

# Configuration
CSV_FILE = "apollo-contacts-export.csv"
TEMPLATE_FILE = "email_template.txt"
SUBJECT_LINE = "Exploring opportunities at {Company Name} - {Your Role}" 

# Replace with your actual role
YOUR_ROLE = "Senior Product Owner / Technical PM" 

def load_template(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def send_email(to_email, subject, body, resume_path=None):
    if not SENDER_EMAIL or not SENDER_PASSWORD:
        print("Error: SENDER_EMAIL or SENDER_APP_PASSWORD not set in .env file.")
        return False

    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = SENDER_EMAIL
    msg['To'] = to_email
    msg.set_content(body)

    # Attach resume if it exists
    if resume_path and os.path.exists(resume_path):
        with open(resume_path, 'rb') as f:
            msg.add_attachment(
                f.read(),
                maintype='application',
                subtype='pdf',
                filename=basename(resume_path)
            )
    elif resume_path:
         print(f"Warning: Resume file not found at {resume_path}. Sending without attachment.")

    try:
        # Use Gmail's SMTP server
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        print(f"Successfully sent email to {to_email}")
        return True
    except Exception as e:
        print(f"Failed to send email to {to_email}. Error: {e}")
        return False

def main():
    print("Starting email campaign script...")
    
    # 1. Read Template
    if not os.path.exists(TEMPLATE_FILE):
        print(f"Error: Template file '{TEMPLATE_FILE}' not found.")
        return
    template = load_template(TEMPLATE_FILE)

    # 2. Read Contacts
    if not os.path.exists(CSV_FILE):
        print(f"Error: Contacts CSV '{CSV_FILE}' not found.")
        return
        
    try:
        # We fill NaN values with empty strings so replace doesn't fail
        df = pd.read_csv(CSV_FILE).fillna("")
    except Exception as e:
         print(f"Error reading CSV: {e}")
         return

    total_emails = len(df[df['Email'] != ""])
    print(f"Found {total_emails} contacts with email addresses.")
    
    count = 0
    for index, row in df.iterrows():
        first_name = str(row.get('First Name', '')).strip()
        company_name = str(row.get('Company Name', '')).strip()
        email = str(row.get('Email', '')).strip()

        if not email:
            print(f"Skipping row {index + 2}: No email address found for {first_name} at {company_name}.")
            continue

        # Personalize subject and body
        personalized_subject = SUBJECT_LINE.replace("{Company Name}", company_name).replace("{Your Role}", YOUR_ROLE)
        personalized_body = template.replace("[First Name]", first_name).replace("[Company Name]", company_name).replace("[Your Role]", YOUR_ROLE)

        print(f"\nPreparing to send to: {first_name} at {company_name} ({email})")
        
        # --- DRY RUN MODE ---
        # To actually send emails, change DRY_RUN to False
        DRY_RUN = False 
        
        if DRY_RUN:
            print("--- DRY RUN ---")
            print(f"Subject: {personalized_subject[100]}")
            print(f"Body snippet: {personalized_body}...")
            print("---------------")
            success = True
        else:
            success = send_email(email, personalized_subject, personalized_body, RESUME_PATH)

        if success and not DRY_RUN:
            count += 1
            # Add a random delay between 2 and 5 minutes (120 to 300 seconds) to avoid spam filters
            delay = random.randint(120, 300) 
            print(f"Waiting for {delay} seconds before next email...")
            time.sleep(delay)

    print(f"\nCampaign finished. Processed {count} emails.")

if __name__ == "__main__":
    main()
