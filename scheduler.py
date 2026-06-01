#!/usr/bin/env python3
"""
Scheduler for automatic Apple Card balance checks
"""

import schedule
import time
import os
from dotenv import load_dotenv
from check_balance import AppleCardChecker

load_dotenv()

def job():
    """Scheduled job to check balance"""
    print("\n[SCHEDULER] Running scheduled balance check...")
    try:
        checker = AppleCardChecker()
        checker.run()
    except Exception as e:
        print(f"[ERROR] Scheduled job failed: {str(e)}")

def start_scheduler():
    """
    Start the scheduler
    Runs balance check every 24 hours by default
    """
    check_interval = int(os.getenv('CHECK_INTERVAL_HOURS', 24))
    
    # Schedule the job
    schedule.every(check_interval).hours.do(job)
    
    print(f"[SCHEDULER] Starting... will check every {check_interval} hours")
    print("[SCHEDULER] Press Ctrl+C to stop")
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute if a job needs to run
    except KeyboardInterrupt:
        print("\n[SCHEDULER] Stopped by user")

if __name__ == '__main__':
    start_scheduler()
