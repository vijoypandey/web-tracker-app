import schedule
import time
import json
import os
from datetime import datetime
from tracker import WebTracker
from email_sender import EmailSender

class TrackingScheduler:
    def __init__(self):
        """Initialize the tracking scheduler"""
        self.tracker = WebTracker()
        self.email_sender = EmailSender()
        self.tracking_data_file = 'tracking_data.json'
    
    def load_tracking_data(self):
        """Load tracking data from file"""
        if os.path.exists(self.tracking_data_file):
            with open(self.tracking_data_file, 'r') as f:
                return json.load(f)
        return {'phrases': [], 'results': {}}
    
    def save_tracking_data(self, data):
        """Save tracking data to file"""
        with open(self.tracking_data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def daily_tracking_job(self):
        """Main job that runs daily to track all phrases and send emails"""
        print(f"Starting daily tracking job at {datetime.now()}")
        
        tracking_data = self.load_tracking_data()
        active_phrases = [entry for entry in tracking_data['phrases'] if entry.get('active', True)]
        
        if not active_phrases:
            print("No active phrases to track")
            return
        
        print(f"Tracking {len(active_phrases)} active phrases")
        
        for entry in active_phrases:
            phrase = entry['phrase']
            email = entry['email']
            
            try:
                print(f"Tracking phrase: '{phrase}' for {email}")
                
                # Search for articles
                articles = self.tracker.search_phrase(phrase)
                
                # Store results
                if 'results' not in tracking_data:
                    tracking_data['results'] = {}
                
                date_key = datetime.now().strftime('%Y-%m-%d')
                if phrase not in tracking_data['results']:
                    tracking_data['results'][phrase] = {}
                
                tracking_data['results'][phrase][date_key] = {
                    'articles': articles,
                    'count': len(articles),
                    'timestamp': datetime.now().isoformat()
                }
                
                self.save_tracking_data(tracking_data)
                
                # Send email report
                if articles:
                    print(f"Found {len(articles)} articles for '{phrase}', sending email to {email}")
                    self.email_sender.send_daily_report(phrase, email, articles)
                else:
                    print(f"No articles found for '{phrase}', sending empty report to {email}")
                    self.email_sender.send_daily_report(phrase, email, [])
                
            except Exception as e:
                print(f"Error tracking phrase '{phrase}': {e}")
        
        print(f"Daily tracking job completed at {datetime.now()}")
    
    def start_scheduler(self):
        """Start the scheduler with daily job"""
        # Schedule daily job at 9:00 AM
        schedule.every().day.at("09:00").do(self.daily_tracking_job)
        
        print("Scheduler started. Daily tracking will run at 9:00 AM")
        print("Press Ctrl+C to stop the scheduler")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        except KeyboardInterrupt:
            print("Scheduler stopped by user")
    
    def run_manual_tracking(self):
        """Run tracking manually for testing"""
        print("Running manual tracking...")
        self.daily_tracking_job()
    
    def test_email_configuration(self):
        """Test email configuration"""
        success, message = self.email_sender.test_email_connection()
        print(f"Email test: {message}")
        return success

if __name__ == "__main__":
    scheduler = TrackingScheduler()
    
    # Check command line arguments
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == "manual":
            scheduler.run_manual_tracking()
        elif sys.argv[1] == "test-email":
            scheduler.test_email_configuration()
        else:
            print("Usage: python scheduler.py [manual|test-email]")
    else:
        scheduler.start_scheduler() 