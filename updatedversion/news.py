"""
News Module - Fetch and display stock news from various APIs
"""

import streamlit as st
import requests
import pandas as pd
from datetime import datetime, timedelta
import json

class NewsAPI:
    """Handle news API integration"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key
        self.base_url = "https://newsapi.org/v2/everything"
    
    def fetch_company_news(self, ticker, days=7):
        """Fetch company-specific news"""
        if not self.api_key or self.api_key == "demo":
            return self._get_demo_news(ticker)
        
        try:
            # Calculate date range
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days)
            
            params = {
                'q': ticker,
                'from': start_date.strftime('%Y-%m-%d'),
                'to': end_date.strftime('%Y-%m-%d'),
                'sortBy': 'publishedAt',
                'apiKey': self.api_key,
                'language': 'en'
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                articles = data.get('articles', [])
                return self._format_articles(articles)
            else:
                return self._get_demo_news(ticker)
                
        except Exception as e:
            st.warning(f"Could not fetch live news: {str(e)}")
            return self._get_demo_news(ticker)
    
    def fetch_market_news(self, days=7):
        """Fetch general market news"""
        if not self.api_key or self.api_key == "demo":
            return self._get_demo_market_news()
        
        try:
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days)
            
            params = {
                'q': 'stock market OR stocks OR trading',
                'from': start_date.strftime('%Y-%m-%d'),
                'to': end_date.strftime('%Y-%m-%d'),
                'sortBy': 'publishedAt',
                'apiKey': self.api_key,
                'language': 'en'
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                articles = data.get('articles', [])
                return self._format_articles(articles)
            else:
                return self._get_demo_market_news()
                
        except Exception as e:
            st.warning(f"Could not fetch market news: {str(e)}")
            return self._get_demo_market_news()
    
    def _format_articles(self, articles):
        """Format articles into standardized structure"""
        formatted = []
        for article in articles[:10]:  # Limit to 10 articles
            formatted.append({
                'title': article.get('title', 'No Title'),
                'source': article.get('source', {}).get('name', 'Unknown'),
                'published': article.get('publishedAt', ''),
                'description': article.get('description', 'No description available'),
                'url': article.get('url', '#'),
                'image': article.get('urlToImage', '')
            })
        return formatted
    
    def _get_demo_news(self, ticker):
        """Return demo news when API is unavailable"""
        return [
            {
                'title': f'{ticker} Stock Analysis: Key Levels to Watch',
                'source': 'Demo Financial News',
                'published': datetime.now().isoformat(),
                'description': f'Technical analysis suggests {ticker} is approaching critical support/resistance levels.',
                'url': '#',
                'image': ''
            },
            {
                'title': f'Market Update: {ticker} Shows Strong Momentum',
                'source': 'Demo Market Insights',
                'published': (datetime.now() - timedelta(hours=5)).isoformat(),
                'description': f'Recent trading activity indicates increased interest in {ticker} shares.',
                'url': '#',
                'image': ''
            },
            {
                'title': f'Analysts Update Price Targets for {ticker}',
                'source': 'Demo Analyst Reports',
                'published': (datetime.now() - timedelta(days=1)).isoformat(),
                'description': f'Several analysts have revised their outlook on {ticker} following recent earnings.',
                'url': '#',
                'image': ''
            }
        ]
    
    def _get_demo_market_news(self):
        """Return demo market news"""
        return [
            {
                'title': 'Global Markets Rally on Positive Economic Data',
                'source': 'Demo Market News',
                'published': datetime.now().isoformat(),
                'description': 'Major indices show gains as investors react to latest economic indicators.',
                'url': '#',
                'image': ''
            },
            {
                'title': 'Tech Sector Leads Market Gains Today',
                'source': 'Demo Tech News',
                'published': (datetime.now() - timedelta(hours=3)).isoformat(),
                'description': 'Technology stocks outperform as sector rotation continues.',
                'url': '#',
                'image': ''
            },
            {
                'title': 'Federal Reserve Maintains Current Policy Stance',
                'source': 'Demo Financial Times',
                'published': (datetime.now() - timedelta(days=1)).isoformat(),
                'description': 'Central bank officials signal continued support for economic recovery.',
                'url': '#',
                'image': ''
            }
        ]


def display_news_section(ticker=None):
    """Display news section in Streamlit"""
    st.header("📰 News & Market Updates")
    
    # API Key configuration
    with st.expander("⚙️ Configure News API (Optional)"):
        st.info("Enter your NewsAPI key to fetch live news. Leave empty for demo mode.")
        api_key = st.text_input(
            "NewsAPI Key", 
            type="password",
            help="Get your free API key at https://newsapi.org"
        )
        if not api_key:
            api_key = "demo"
    
    news_api = NewsAPI(api_key)
    
    # Create tabs for different news sections
    tab1, tab2 = st.tabs(["📊 Stock News", "🌍 Market News"])
    
    with tab1:
        if ticker:
            st.subheader(f"Latest News for {ticker}")
            news_articles = news_api.fetch_company_news(ticker)
            display_news_cards(news_articles)
        else:
            st.info("👈 Select a stock ticker from the main dashboard to see company-specific news")
    
    with tab2:
        st.subheader("General Market News")
        market_news = news_api.fetch_market_news()
        display_news_cards(market_news)


def display_news_cards(articles):
    """Display news articles in card format"""
    if not articles:
        st.warning("No news articles available at the moment.")
        return
    
    for article in articles:
        with st.container():
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.markdown(f"### [{article['title']}]({article['url']})")
                st.caption(f"📅 {format_date(article['published'])} | 📰 {article['source']}")
                st.write(article['description'])
            
            with col2:
                if article['image']:
                    try:
                        st.image(article['image'], use_container_width=True)
                    except:
                        pass
            
            st.markdown("---")


def format_date(date_string):
    """Format ISO date string to readable format"""
    try:
        dt = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
        return dt.strftime('%B %d, %Y %I:%M %p')
    except:
        return date_string
