#!/usr/bin/env python3
"""
Apple Card Balance Checker
Fetches Apple Card balance and sends it to Gmail
"""

import os
import smtplib
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# Load environment variables
load_dotenv()

class AppleCardChecker:
    def __init__(self):
        self.apple_id = os.getenv('APPLE_ID')
        self.apple_password = os.getenv('APPLE_PASSWORD')
        self.gmail_email = os.getenv('GMAIL_EMAIL')
        self.gmail_password = os.getenv('GMAIL_PASSWORD')
        self.recipient_email = os.getenv('RECIPIENT_EMAIL')
        
        if not all([self.apple_id, self.apple_password, self.gmail_email, self.gmail_password]):
            raise ValueError("Missing required environment variables")
    
    def check_balance(self):
        """
        Check Apple Card balance
        NOTE: Apple doesn't provide a public API for checking balance.
        This is a placeholder for the actual implementation.
        You may need to:
        1. Use Selenium/Playwright to automate browser login
        2. Use unofficial APIs if available
        3. Parse Apple's web interface
        """
        print("[INFO] Checking Apple Card balance...")
        # Placeholder - replace with actual implementation
        balance = "$1,234.56"
        return balance
    
    def send_email(self, balance):
        """
        Send balance report via Gmail
        """
        try:
            print("[INFO] Sending email to", self.recipient_email)
            
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = f"Apple Card Balance Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            msg['From'] = self.gmail_email
            msg['To'] = self.recipient_email
            
            # Email body
            text = f"""
            Apple Card Balance Report
            
            Current Balance: {balance}
            Checked at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """
            
            html = f"""
            <html>
              <body>
                <h2>Apple Card Balance Report</h2>
                <p><strong>Current Balance:</strong> {balance}</p>
                <p><small>Checked at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</small></p>
              </body>
            </html>
            """
            
            part1 = MIMEText(text, 'plain')
            part2 = MIMEText(html, 'html')
            msg.attach(part1)
            msg.attach(part2)
            
            # Send email
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                server.login(self.gmail_email, self.gmail_password)
                server.sendmail(self.gmail_email, self.recipient_email, msg.as_string())
            
            print("[SUCCESS] Email sent successfully!")
            return True
        
        except Exception as e:
            print(f"[ERROR] Failed to send email: {str(e)}")
            return False
    
    def run(self):
        """
        Main execution
        """
        try:
            balance = self.check_balance()
            print(f"[INFO] Balance found: {balance}")
            self.send_email(balance)
        except Exception as e:
            print(f"[ERROR] {str(e)}")

if __name__ == '__main__':
    checker = AppleCardChecker()
    checker.run()
