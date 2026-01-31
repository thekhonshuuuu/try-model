"""
Sentiment Analysis Module
BERT-based sentiment analysis for Reddit/News with stock-specific ratings
"""

import pandas as pd
import numpy as np
import json
import re
from datetime import datetime
from typing import Dict, List
import warnings
warnings.filterwarnings('ignore')


class RedditSentimentAnalyzer:
    """Analyze Reddit sentiment with BERT"""
    
    def __init__(self):
        self.df = None
        self.sentiment_model = None
        self._initialize_model()
        
        # NEPSE stock symbols
        self.stock_symbols = [
            'NABIL', 'NICA', 'ADBL', 'SCB', 'HBL', 'EBL', 'BOKL', 'NIB',
            'NBL', 'SBL', 'KBL', 'GBIME', 'CBL', 'PRVU', 'SBI', 'MBL',
            'LBL', 'NMBL', 'UPPER', 'CHCL', 'NHPC', 'AKPL', 'API', 'HIDCL'
        ]
    
    def _initialize_model(self):
        """Initialize BERT sentiment model"""
        try:
            from transformers import pipeline
            
            # Use lightweight CPU-safe model
            self.sentiment_model = pipeline(
                "sentiment-analysis",
                model="distilbert-base-uncased-finetuned-sst-2-english",
                device=-1  # CPU only
            )
            
        except Exception as e:
            print(f"BERT not available: {e}")
            self.sentiment_model = None
    
    def fetch_reddit_data(self):
        """Fetch data from Reddit r/NepalStock"""
        try:
            import requests
            
            url = "https://www.reddit.com/r/NepalStock/.json"
            headers = {'User-Agent': 'Mozilla/5.0'}
            
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                # Parse Reddit data
                posts = []
                for child in data['data']['children']:
                    post = child['data']
                    posts.append({
                        'date': datetime.fromtimestamp(post.get('created_utc', 0)),
                        'title': post.get('title', ''),
                        'body': post.get('selftext', ''),
                        'score': post.get('score', 0),
                        'author': post.get('author', 'unknown'),
                        'num_comments': post.get('num_comments', 0)
                    })
                
                self.df = pd.DataFrame(posts)
                
                # Save locally
                with open('r_nepalstock.json', 'w') as f:
                    json.dump(data, f, indent=2)
                
                return True
            
            return False
            
        except Exception as e:
            print(f"Failed to fetch Reddit data: {e}")
            return False
    
    def load_from_file(self, file):
        """Load data from uploaded file"""
        try:
            if file.name.endswith('.json'):
                data = json.load(file)
                
                # Parse JSON
                posts = []
                
                if isinstance(data, dict) and 'data' in data:
                    # Reddit API format
                    for child in data['data']['children']:
                        post = child['data']
                        posts.append({
                            'date': datetime.fromtimestamp(post.get('created_utc', 0)),
                            'title': post.get('title', ''),
                            'body': post.get('selftext', ''),
                            'score': post.get('score', 0)
                        })
                else:
                    # Generic format
                    posts = data if isinstance(data, list) else [data]
                
                self.df = pd.DataFrame(posts)
                
            elif file.name.endswith('.csv'):
                self.df = pd.read_csv(file)
                self.df['date'] = pd.to_datetime(self.df['date'], errors='coerce')
            
            return True
            
        except Exception as e:
            print(f"Failed to load file: {e}")
            return False
    
    def generate_sample_data(self):
        """Generate sample Reddit data"""
        sample_posts = [
            {
                'date': datetime.now(),
                'title': 'NABIL showing strong bullish momentum',
                'body': 'Technical indicators suggest continued upward trend for NABIL. Volume is increasing.',
                'score': 15
            },
            {
                'date': datetime.now(),
                'title': 'Market crash incoming?',
                'body': 'Seeing bearish signals across multiple stocks including NICA and ADBL.',
                'score': -5
            },
            {
                'date': datetime.now(),
                'title': 'Banking sector looks stable',
                'body': 'ADBL, SCB, and HBL showing good fundamentals. Long-term buy.',
                'score': 10
            },
            {
                'date': datetime.now(),
                'title': 'NEPSE index reaches new high!',
                'body': 'Great day for the market. Most stocks in green including NABIL.',
                'score': 25
            },
            {
                'date': datetime.now(),
                'title': 'NICA announcement positive',
                'body': 'NICA just announced good quarterly results. Stock should rise.',
                'score': 12
            }
        ]
        
        self.df = pd.DataFrame(sample_posts)
        return self.df
    
    def get_data(self):
        """Get current dataframe"""
        return self.df
    
    def analyze_sentiment(self, df):
        """Analyze sentiment of posts"""
        
        if df is None or df.empty:
            return df
        
        # Combine title and body
        df['combined_text'] = df['title'].fillna('') + ' ' + df['body'].fillna('')
        
        # Analyze each post
        sentiments = []
        
        for text in df['combined_text']:
            sentiment = self._analyze_text(text)
            sentiments.append(sentiment)
        
        df['sentiment'] = [s['label'] for s in sentiments]
        df['sentiment_score'] = [s['score'] for s in sentiments]
        
        self.df = df
        return df
    
    def _analyze_text(self, text):
        """Analyze single text with BERT or fallback"""
        
        if self.sentiment_model:
            try:
                # Clean and truncate text
                text = self._clean_text(text)
                
                if len(text) < 3:
                    return {'label': 'Neutral', 'score': 0.5}
                
                # Truncate to 512 tokens
                text = text[:500]
                
                # Get BERT prediction
                result = self.sentiment_model(text)[0]
                
                # Map labels
                label = 'Positive' if result['label'] == 'POSITIVE' else 'Negative'
                score = result['score']
                
                # Normalize score to 0-1 range
                if label == 'Negative':
                    score = 1 - score
                
                return {'label': label, 'score': score}
                
            except Exception as e:
                return self._fallback_sentiment(text)
        else:
            return self._fallback_sentiment(text)
    
    def _clean_text(self, text):
        """Clean text for analysis"""
        if not text:
            return ""
        
        text = str(text)
        text = re.sub(r'http\S+|www\S+', '', text)  # Remove URLs
        text = re.sub(r'[^\w\s.!?]', '', text)  # Remove special chars
        text = ' '.join(text.split())  # Remove extra spaces
        
        return text
    
    def _fallback_sentiment(self, text):
        """Rule-based sentiment fallback"""
        text = text.lower()
        
        positive_words = [
            'bullish', 'buy', 'growth', 'profit', 'gain', 'up', 'high',
            'strong', 'good', 'great', 'positive', 'rise', 'rally'
        ]
        
        negative_words = [
            'bearish', 'sell', 'loss', 'down', 'low', 'weak', 'bad',
            'crash', 'fall', 'decline', 'drop', 'negative'
        ]
        
        pos_count = sum(word in text for word in positive_words)
        neg_count = sum(word in text for word in negative_words)
        
        if pos_count > neg_count:
            score = min(0.5 + (pos_count * 0.1), 0.95)
            return {'label': 'Positive', 'score': score}
        elif neg_count > pos_count:
            score = max(0.5 - (neg_count * 0.1), 0.05)
            return {'label': 'Negative', 'score': score}
        else:
            return {'label': 'Neutral', 'score': 0.5}
    
    def extract_stock_sentiment(self, df):
        """Extract sentiment for each stock symbol"""
        
        if df is None or df.empty:
            return {}
        
        stock_sentiments = {}
        
        for symbol in self.stock_symbols:
            # Find mentions
            mask = df['combined_text'].str.contains(symbol, case=False, na=False)
            stock_posts = df[mask]
            
            if len(stock_posts) > 0:
                avg_sentiment = stock_posts['sentiment_score'].mean()
                
                # Map to rating
                rating, emoji = self._get_rating(avg_sentiment)
                
                stock_sentiments[symbol] = {
                    'mentions': len(stock_posts),
                    'avg_sentiment': avg_sentiment,
                    'rating': rating,
                    'emoji': emoji,
                    'posts': stock_posts
                }
        
        return stock_sentiments
    
    def _get_rating(self, score):
        """Map sentiment score to rating"""
        
        if score > 0.7:
            return "Strong Buy", "🚀"
        elif score > 0.55:
            return "Buy", "✅"
        elif score > 0.45:
            return "Hold", "⚖️"
        elif score > 0.3:
            return "Sell", "❌"
        else:
            return "Strong Sell", "🔻"
    
    def get_sentiment_summary(self, df):
        """Get overall sentiment summary"""
        
        if df is None or df.empty:
            return {}
        
        total = len(df)
        positive = (df['sentiment'] == 'Positive').sum()
        negative = (df['sentiment'] == 'Negative').sum()
        neutral = total - positive - negative
        
        return {
            'total': total,
            'positive': int(positive),
            'neutral': int(neutral),
            'negative': int(negative),
            'positive_pct': (positive / total * 100) if total > 0 else 0,
            'neutral_pct': (neutral / total * 100) if total > 0 else 0,
            'negative_pct': (negative / total * 100) if total > 0 else 0
        }
