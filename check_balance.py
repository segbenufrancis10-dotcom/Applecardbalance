#!/usr/bin/env python3
"""
Apple Card Balance Checker
Manually input balance and send it to Gmail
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
        self.gmail_email = os.getenv('GMAIL_EMAIL')
        self.gmail_password = os.getenv('GMAIL_PASSWORD')
        self.recipient_email = os.getenv('RECIPIENT_EMAIL')
        
        if not all([self.gmail_email, self.gmail_password, self.recipient_email]):
            raise ValueError("Missing required environment variables: GMAIL_EMAIL, GMAIL_PASSWORD, RECIPIENT_EMAIL")
    
    def get_balance_from_user(self):
        """
        Prompt user to manually input their Apple Card balance
        """
        print("\n" + "="*50)
        print("Apple Card Balance Checker")
        print("="*50)
        
        while True:
            try:
                balance_input = input("\nEnter your Apple Card balance (e.g., 1234.56): $").strip()
                
                # Validate the input is a valid number
                balance = float(balance_input)
                
                # Format as currency
                formatted_balance = f"${balance:,.2f}"
                
                print(f"\n✓ Balance entered: {formatted_balance}")
                return formatted_balance
            
            except ValueError:
                print("❌ Invalid input. Please enter a valid number (e.g., 1234.56)")
    
    def send_email(self, balance):
        """
        Send balance report via Gmail
        """
        try:
            print(f"\n📧 Sending email to {self.recipient_email}...")
            
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = f"Apple Card Balance Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            msg['From'] = self.gmail_email
            msg['To'] = self.recipient_email
            
            # Email body
            text = f"""\
Apple Card Balance Report

Current Balance: {balance}
Checked at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---
This is an automated report from your Apple Card Balance Checker.
            """
            
            html = f"""\
<html>
  <body style="font-family: Arial, sans-serif;">
    <div style="background-color: #f5f5f5; padding: 20px; border-radius: 5px;">
      <h2 style="color: #333;">Apple Card Balance Report</h2>
      <hr>
      <p><strong>Current Balance:</strong></p>
      <p style="font-size: 24px; color: #007AFF; font-weight: bold;">{balance}</p>
      <p><small style="color: #999;">Checked at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</small></p>
      <hr>
      <p><small style="color: #999;">This is an automated report from your Apple Card Balance Checker.</small></p>
    </div>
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
            
            print("✅ Email sent successfully!")
            return True
        
        except smtplib.SMTPAuthenticationError:
            print("❌ Email authentication failed. Check your Gmail credentials and App Password.")
            return False
        except Exception as e:
            print(f"❌ Failed to send email: {str(e)}")
            return False
    
    def run(self):
        """
        Main execution
        """
        try:
            # Get balance from user input
            balance = self.get_balance_from_user()
            
            # Send via email
            self.send_email(balance)
        
        except KeyboardInterrupt:
            print("\n\n⚠️  Operation cancelled by user.")
        except Exception as e:
            print(f"❌ Error: {str(e)}")

if __name__ == '__main__':
    try:
        checker = AppleCardChecker()
        checker.run()
    except ValueError as e:
        print(f"❌ Configuration Error: {str(e)}")
        print("\nPlease make sure your .env file is set up correctly with:")
        print("- GMAIL_EMAIL")
        print("- GMAIL_PASSWORD (App Password)")
        print("- RECIPIENT_EMAIL")
