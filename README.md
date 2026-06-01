# Apple Card Balance Checker

This project checks your Apple Card balance and sends the results to your Gmail account.

## Features
- Fetches Apple Card balance
- Sends balance updates via Gmail
- Automated scheduling support

## Prerequisites
- Python 3.8+
- Apple Card account
- Gmail account with App Password enabled

## Installation

1. Clone the repository:
```bash
git clone https://github.com/segbenufrancis10-dotcom/Applecardbalance.git
cd Applecardbalance
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your credentials.

## Configuration

Create a `.env` file with the following:
```
APPLE_ID=your_apple_id@icloud.com
APPLE_PASSWORD=your_app_password
GMAIL_EMAIL=your_gmail@gmail.com
GMAIL_PASSWORD=your_gmail_app_password
RECIPIENT_EMAIL=recipient@gmail.com
```

## Usage

```bash
python check_balance.py
```

## Security Notes
- Never commit `.env` file to version control
- Use App Passwords instead of account passwords
- Keep credentials secure

## License
MIT
