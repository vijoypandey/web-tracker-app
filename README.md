# Web Tracker - News & Article Monitoring App

A comprehensive web application that tracks news articles and web content for specific phrases, sending daily email reports with article summaries and source links.

## Features

- **Exact Phrase Tracking**: Monitor specific phrases across multiple news sources
- **Daily Email Reports**: Receive automated daily summaries with article counts and links
- **Multiple News Sources**: Integrates with News API, RSS feeds, and web scraping
- **Web Interface**: Modern, responsive web UI for managing tracked phrases
- **Real-time Tracking**: Manual tracking option for immediate results
- **Email Notifications**: Beautiful HTML and text email reports
- **Scheduled Automation**: Daily automated tracking at 9:00 AM

## Screenshots

The application features a modern web interface with:
- Sidebar for adding new phrases and quick actions
- Main content area showing all tracked phrases
- Status indicators for active/inactive tracking
- Modal dialogs for viewing results
- Toast notifications for user feedback

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Setup

1. **Clone or download the project**
   ```bash
   cd ~/Documents/Code/web-tracker-app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   cp env.example .env
   ```
   
   Edit `.env` file with your configuration:
   ```env
   # News API (Optional but recommended)
   NEWS_API_KEY=your_news_api_key_here
   
   # Email Configuration (Required)
   EMAIL_ADDRESS=your_email@gmail.com
   EMAIL_PASSWORD=your_app_password
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587
   ```

### Email Setup

For Gmail users:
1. Enable 2-factor authentication
2. Generate an App Password: https://myaccount.google.com/apppasswords
3. Use the App Password in your `.env` file

## Usage

### Starting the Web Application

```bash
python app.py
```

The web interface will be available at `http://localhost:5000`

### Starting the Daily Scheduler

```bash
python scheduler.py
```

This will start the daily tracking scheduler that runs at 9:00 AM.

### Manual Tracking

```bash
python scheduler.py manual
```

Run manual tracking for all active phrases.

### Testing Email Configuration

```bash
python scheduler.py test-email
```

Test your email configuration.

## Web Interface Guide

### Adding a Phrase

1. Enter the exact phrase you want to track
2. Provide your email address for daily reports
3. Click "Add Phrase"

### Managing Phrases

- **Activate/Deactivate**: Toggle tracking on/off
- **Track Now**: Run immediate tracking for a phrase
- **View Results**: See historical tracking results
- **Delete**: Remove a phrase from tracking

### Quick Actions

- **Refresh List**: Reload the phrases list
- **Test Email**: Test email configuration
- **Manual Track**: Run tracking for all phrases

## API Endpoints

### Web Interface
- `GET /` - Main web interface
- `GET /phrases` - Get all tracked phrases
- `POST /add_phrase` - Add new phrase
- `POST /toggle_phrase` - Toggle phrase status
- `POST /delete_phrase` - Delete phrase
- `POST /manual_track` - Manual tracking
- `GET /results/<phrase>` - Get results for phrase

## Configuration Options

### News API (Recommended)
- Sign up at https://newsapi.org/
- Free tier allows 1,000 requests per day
- Provides high-quality news articles

### RSS Feeds
The app includes popular RSS feeds:
- BBC News
- CNN
- Reuters
- NPR
- TechCrunch
- VentureBeat

### Email Reports
- HTML and text versions
- Grouped by source
- Article summaries and links
- Daily at 9:00 AM

## File Structure

```
web-tracker-app/
├── app.py                 # Main Flask application
├── tracker.py            # Web tracking logic
├── email_sender.py       # Email functionality
├── scheduler.py          # Daily scheduler
├── requirements.txt      # Python dependencies
├── env.example          # Environment variables template
├── README.md            # This file
├── templates/
│   └── index.html       # Web interface template
├── static/
│   ├── css/
│   │   └── style.css    # Custom styles
│   └── js/
│       └── app.js       # Frontend JavaScript
└── tracking_data.json   # Data storage (created automatically)
```

## Features in Detail

### Exact Phrase Matching
- Uses exact phrase matching with quotes
- Searches across multiple sources
- Removes duplicate articles

### Email Reports
- Beautiful HTML formatting
- Text fallback for email clients
- Article summaries and source links
- Daily automated delivery

### Web Interface
- Modern, responsive design
- Real-time updates
- Toast notifications
- Modal dialogs for results

### Data Storage
- JSON-based storage (can be upgraded to database)
- Persistent tracking data
- Historical results

## Troubleshooting

### Email Issues
- Check your email credentials
- For Gmail, use App Passwords
- Verify SMTP settings

### News API Issues
- Verify your API key
- Check daily request limits
- API is optional - app works without it

### Tracking Issues
- Check internet connection
- Verify phrase spelling
- Some sources may be temporarily unavailable

## Development

### Adding New RSS Feeds
Edit `tracker.py` and add to `self.rss_feeds` list.

### Customizing Email Templates
Modify `email_sender.py` HTML and text templates.

### Database Integration
Replace JSON storage with SQLite/PostgreSQL for production.

## License

This project is open source and available under the MIT License.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the configuration
3. Test with manual tracking first
4. Check the logs for error messages

## Future Enhancements

- Database integration
- More news sources
- Advanced filtering options
- Mobile app
- API rate limiting
- User authentication
- Multiple email recipients
- Custom tracking schedules 