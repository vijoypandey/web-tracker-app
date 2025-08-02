# Import compatibility fixes first
import compatibility

import requests
from bs4 import BeautifulSoup
import feedparser
from newsapi import NewsApiClient
import os
from datetime import datetime, timedelta
import time
import json
from urllib.parse import urljoin, urlparse
import re

class WebTracker:
    def __init__(self):
        """Initialize the web tracker with API keys and configuration"""
        self.news_api_key = os.getenv('NEWS_API_KEY', '')
        self.user_agent = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        
        # Initialize News API client if key is available
        if self.news_api_key:
            self.news_api = NewsApiClient(api_key=self.news_api_key)
        else:
            self.news_api = None
            print("Warning: NEWS_API_KEY not set. News API features will be disabled.")
        
        # RSS feeds for additional news sources
        self.rss_feeds = [
            'https://feeds.bbci.co.uk/news/rss.xml',
            'https://rss.cnn.com/rss/edition.rss',
            'https://feeds.reuters.com/reuters/topNews',
            'https://feeds.npr.org/1001/rss.xml',
            'https://feeds.feedburner.com/TechCrunch/',
            'https://feeds.feedburner.com/venturebeat/SZYF',
        ]
        
        # Search engines for web scraping
        self.search_engines = [
            'https://www.google.com/search',
            'https://www.bing.com/search',
        ]
    
    def search_phrase(self, phrase):
        """
        Search for articles containing the exact phrase
        Returns a list of article dictionaries
        """
        articles = []
        
        # Search using News API
        if self.news_api:
            articles.extend(self._search_news_api(phrase))
        
        # Search using RSS feeds
        articles.extend(self._search_rss_feeds(phrase))
        
        # Search using web scraping (limited to avoid rate limiting)
        articles.extend(self._search_web_scraping(phrase))
        
        # Remove duplicates based on URL
        seen_urls = set()
        unique_articles = []
        for article in articles:
            if article['url'] not in seen_urls:
                seen_urls.add(article['url'])
                unique_articles.append(article)
        
        return unique_articles
    
    def _search_news_api(self, phrase):
        """Search using News API"""
        articles = []
        try:
            # Search for articles from the last 7 days
            from_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
            
            response = self.news_api.get_everything(
                q=f'"{phrase}"',  # Exact phrase match
                from_param=from_date,
                language='en',
                sort_by='relevancy',
                page_size=100
            )
            
            for article in response.get('articles', []):
                articles.append({
                    'title': article.get('title', ''),
                    'url': article.get('url', ''),
                    'source': article.get('source', {}).get('name', 'News API'),
                    'published_at': article.get('publishedAt', ''),
                    'description': article.get('description', ''),
                    'content': article.get('content', ''),
                    'search_method': 'news_api'
                })
                
        except Exception as e:
            print(f"Error searching News API: {e}")
        
        return articles
    
    def _search_rss_feeds(self, phrase):
        """Search RSS feeds for the phrase"""
        articles = []
        
        for feed_url in self.rss_feeds:
            try:
                feed = feedparser.parse(feed_url)
                
                for entry in feed.entries:
                    # Check if phrase appears in title or description
                    title = entry.get('title', '').lower()
                    description = entry.get('summary', '').lower()
                    phrase_lower = phrase.lower()
                    
                    if phrase_lower in title or phrase_lower in description:
                        articles.append({
                            'title': entry.get('title', ''),
                            'url': entry.get('link', ''),
                            'source': feed.feed.get('title', 'RSS Feed'),
                            'published_at': entry.get('published', ''),
                            'description': entry.get('summary', ''),
                            'content': entry.get('summary', ''),
                            'search_method': 'rss_feed'
                        })
                
                time.sleep(1)  # Be respectful to RSS feeds
                
            except Exception as e:
                print(f"Error parsing RSS feed {feed_url}: {e}")
        
        return articles
    
    def _search_web_scraping(self, phrase):
        """Search using web scraping (limited implementation)"""
        articles = []
        
        # This is a simplified implementation
        # In production, you'd want to use proper search APIs or be very careful with scraping
        
        try:
            # Search for news articles using a simple approach
            search_query = f'"{phrase}" news'
            
            # Use a news search API or limited web scraping
            # For now, we'll return empty results to avoid rate limiting issues
            pass
            
        except Exception as e:
            print(f"Error in web scraping: {e}")
        
        return articles
    
    def get_daily_summary(self, phrase, email):
        """
        Get daily summary of articles for a phrase
        Returns summary data for email
        """
        articles = self.search_phrase(phrase)
        
        # Group articles by source
        sources = {}
        for article in articles:
            source = article['source']
            if source not in sources:
                sources[source] = []
            sources[source].append(article)
        
        summary = {
            'phrase': phrase,
            'total_articles': len(articles),
            'date': datetime.now().strftime('%Y-%m-%d'),
            'sources': sources,
            'articles': articles
        }
        
        return summary
    
    def validate_url(self, url):
        """Validate if a URL is accessible"""
        try:
            headers = {'User-Agent': self.user_agent}
            response = requests.head(url, headers=headers, timeout=10)
            return response.status_code == 200
        except:
            return False
    
    def extract_domain(self, url):
        """Extract domain from URL"""
        try:
            parsed = urlparse(url)
            return parsed.netloc
        except:
            return 'unknown' 