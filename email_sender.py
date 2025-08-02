import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from datetime import datetime
import json

class EmailSender:
    def __init__(self):
        """Initialize email sender with configuration"""
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', '587'))
        self.email_address = os.getenv('EMAIL_ADDRESS', '')
        self.email_password = os.getenv('EMAIL_PASSWORD', '')
        
        if not self.email_address or not self.email_password:
            print("Warning: EMAIL_ADDRESS or EMAIL_PASSWORD not set. Email features will be disabled.")
    
    def send_daily_report(self, phrase, email, articles):
        """
        Send daily report email with article summary
        
        Args:
            phrase (str): The tracked phrase
            email (str): Recipient email address
            articles (list): List of article dictionaries
        """
        if not self.email_address or not self.email_password:
            print("Email not configured. Skipping email send.")
            return False
        
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = f'Daily Report: "{phrase}" - {len(articles)} articles found'
            msg['From'] = self.email_address
            msg['To'] = email
            
            # Create HTML content
            html_content = self._create_html_report(phrase, articles)
            text_content = self._create_text_report(phrase, articles)
            
            # Attach both HTML and text versions
            msg.attach(MIMEText(text_content, 'plain'))
            msg.attach(MIMEText(html_content, 'html'))
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_address, self.email_password)
                server.send_message(msg)
            
            print(f"Daily report sent to {email} for phrase '{phrase}'")
            return True
            
        except Exception as e:
            print(f"Error sending email: {e}")
            return False
    
    def _create_html_report(self, phrase, articles):
        """Create HTML version of the daily report"""
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Daily Report: {phrase}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                .header {{ background-color: #f8f9fa; padding: 20px; border-radius: 5px; }}
                .summary {{ margin: 20px 0; }}
                .article {{ border: 1px solid #ddd; margin: 10px 0; padding: 15px; border-radius: 5px; }}
                .article-title {{ font-weight: bold; color: #007bff; }}
                .article-source {{ color: #6c757d; font-size: 0.9em; }}
                .article-description {{ margin: 10px 0; }}
                .article-link {{ color: #28a745; text-decoration: none; }}
                .no-articles {{ color: #6c757d; font-style: italic; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>Daily Web Tracking Report</h1>
                <p><strong>Phrase:</strong> "{phrase}"</p>
                <p><strong>Date:</strong> {datetime.now().strftime('%Y-%m-%d')}</p>
                <p><strong>Articles Found:</strong> {len(articles)}</p>
            </div>
        """
        
        if articles:
            html += '<div class="summary">'
            html += f'<h2>Found {len(articles)} articles containing "{phrase}"</h2>'
            
            # Group by source
            sources = {}
            for article in articles:
                source = article.get('source', 'Unknown')
                if source not in sources:
                    sources[source] = []
                sources[source].append(article)
            
            for source, source_articles in sources.items():
                html += f'<h3>{source} ({len(source_articles)} articles)</h3>'
                
                for article in source_articles:
                    html += '<div class="article">'
                    html += f'<div class="article-title">{article.get("title", "No title")}</div>'
                    html += f'<div class="article-source">{article.get("source", "Unknown source")}</div>'
                    
                    if article.get('published_at'):
                        html += f'<div class="article-source">Published: {article.get("published_at")}</div>'
                    
                    if article.get('description'):
                        html += f'<div class="article-description">{article.get("description")}</div>'
                    
                    if article.get('url'):
                        html += f'<div><a href="{article.get("url")}" class="article-link">Read Article</a></div>'
                    
                    html += '</div>'
        else:
            html += '<div class="no-articles">'
            html += f'<p>No articles found containing "{phrase}" today.</p>'
            html += '</div>'
        
        html += """
            <div style="margin-top: 30px; padding: 15px; background-color: #f8f9fa; border-radius: 5px;">
                <p><small>This report was generated automatically by your web tracking service.</small></p>
            </div>
        </body>
        </html>
        """
        
        return html
    
    def _create_text_report(self, phrase, articles):
        """Create text version of the daily report"""
        text = f"""
Daily Web Tracking Report
========================

Phrase: "{phrase}"
Date: {datetime.now().strftime('%Y-%m-%d')}
Articles Found: {len(articles)}

"""
        
        if articles:
            text += f"Found {len(articles)} articles containing '{phrase}':\n\n"
            
            # Group by source
            sources = {}
            for article in articles:
                source = article.get('source', 'Unknown')
                if source not in sources:
                    sources[source] = []
                sources[source].append(article)
            
            for source, source_articles in sources.items():
                text += f"{source} ({len(source_articles)} articles):\n"
                text += "=" * (len(source) + 20) + "\n\n"
                
                for i, article in enumerate(source_articles, 1):
                    text += f"{i}. {article.get('title', 'No title')}\n"
                    text += f"   Source: {article.get('source', 'Unknown')}\n"
                    
                    if article.get('published_at'):
                        text += f"   Published: {article.get('published_at')}\n"
                    
                    if article.get('description'):
                        text += f"   Description: {article.get('description')}\n"
                    
                    if article.get('url'):
                        text += f"   URL: {article.get('url')}\n"
                    
                    text += "\n"
        else:
            text += f"No articles found containing '{phrase}' today.\n"
        
        text += "\n---\nThis report was generated automatically by your web tracking service."
        
        return text
    
    def test_email_connection(self):
        """Test email configuration"""
        if not self.email_address or not self.email_password:
            return False, "Email not configured"
        
        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_address, self.email_password)
            return True, "Email configuration is working"
        except Exception as e:
            return False, f"Email configuration error: {e}" 