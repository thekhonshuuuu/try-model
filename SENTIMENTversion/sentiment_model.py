"""
Sentiment Analysis Model
Uses BERT transformer for sentiment classification
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
import re


class SentimentAnalyzer:
    """
    Sentiment analyzer using transformers (BERT-based)
    Gracefully handles missing dependencies
    """
    
    def __init__(self):
        self.model = None
        self.initialized = False
        
        try:
            from transformers import pipeline
            # Use a lightweight sentiment model
            self.model = pipeline(
                "sentiment-analysis",
                model="distilbert-base-uncased-finetuned-sst-2-english",
                device=-1  # CPU only
            )
            self.initialized = True
        except Exception as e:
            print(f"Warning: Could not initialize sentiment model: {e}")
    
    def analyze_text(self, text: str) -> Dict:
        """
        Analyze sentiment of a single text
        
        Args:
            text: Text to analyze
        
        Returns:
            dict: {label, score, sentiment}
        """
        if not self.initialized:
            return self._fallback_sentiment(text)
        
        try:
            # Clean text
            text = self._clean_text(text)
            
            if not text or len(text) < 3:
                return {'label': 'NEUTRAL', 'score': 0.5, 'sentiment': 'Neutral'}
            
            # Truncate if too long (BERT limit is 512 tokens)
            if len(text) > 500:
                text = text[:500]
            
            # Get prediction
            result = self.model(text)[0]
            
            # Map to our sentiment labels
            sentiment = self._map_sentiment(result['label'], result['score'])
            
            return {
                'label': sentiment,
                'score': result['score'],
                'sentiment': sentiment
            }
            
        except Exception as e:
            return self._fallback_sentiment(text)
    
    def analyze_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Analyze sentiment for entire DataFrame
        
        Args:
            df: DataFrame with 'title' and 'body' columns
        
        Returns:
            DataFrame with sentiment columns added
        """
        # Combine title and body
        df['combined_text'] = df['title'].fillna('') + ' ' + df['body'].fillna('')
        
        # Analyze each row
        sentiments = []
        for text in df['combined_text']:
            sentiments.append(self.analyze_text(text))
        
        # Add results to DataFrame
        df['sentiment'] = [s['sentiment'] for s in sentiments]
        df['sentiment_score'] = [s['score'] for s in sentiments]
        
        return df
    
    def _clean_text(self, text: str) -> str:
        """Clean and prepare text for analysis"""
        if not text:
            return ""
        
        # Convert to string
        text = str(text)
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+', '', text)
        
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s.!?]', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def _map_sentiment(self, label: str, score: float) -> str:
        """Map BERT labels to our sentiment categories"""
        label = label.upper()
        
        # BERT outputs POSITIVE/NEGATIVE
        if 'POSITIVE' in label:
            return 'Positive'
        elif 'NEGATIVE' in label:
            return 'Negative'
        else:
            return 'Neutral'
    
    def _fallback_sentiment(self, text: str) -> Dict:
        """
        Simple rule-based fallback when BERT is unavailable
        """
        text = text.lower()
        
        # Positive keywords
        positive_words = [
            'bullish', 'buy', 'growth', 'profit', 'gain', 'up', 'high',
            'strong', 'good', 'great', 'excellent', 'positive', 'rise',
            'increase', 'opportunity', 'momentum', 'rally', 'surge'
        ]
        
        # Negative keywords
        negative_words = [
            'bearish', 'sell', 'loss', 'down', 'low', 'weak', 'bad',
            'crash', 'fall', 'decrease', 'risk', 'decline', 'drop',
            'negative', 'warning', 'danger', 'bear', 'dump'
        ]
        
        # Count occurrences
        pos_count = sum(word in text for word in positive_words)
        neg_count = sum(word in text for word in negative_words)
        
        # Determine sentiment
        if pos_count > neg_count:
            sentiment = 'Positive'
            score = min(0.5 + (pos_count * 0.1), 0.95)
        elif neg_count > pos_count:
            sentiment = 'Negative'
            score = min(0.5 + (neg_count * 0.1), 0.95)
        else:
            sentiment = 'Neutral'
            score = 0.5
        
        return {
            'label': sentiment,
            'score': score,
            'sentiment': sentiment
        }
    
    def get_sentiment_summary(self, df: pd.DataFrame) -> Dict:
        """
        Get sentiment distribution summary
        
        Args:
            df: DataFrame with sentiment column
        
        Returns:
            dict: Summary statistics
        """
        if 'sentiment' not in df.columns:
            df = self.analyze_dataframe(df)
        
        total = len(df)
        
        summary = {
            'total_posts': total,
            'positive': int((df['sentiment'] == 'Positive').sum()),
            'neutral': int((df['sentiment'] == 'Neutral').sum()),
            'negative': int((df['sentiment'] == 'Negative').sum()),
            'positive_pct': float((df['sentiment'] == 'Positive').sum() / total * 100),
            'neutral_pct': float((df['sentiment'] == 'Neutral').sum() / total * 100),
            'negative_pct': float((df['sentiment'] == 'Negative').sum() / total * 100),
            'avg_score': float(df['sentiment_score'].mean()) if 'sentiment_score' in df.columns else 0.5
        }
        
        return summary
    
    def extract_keywords(self, df: pd.DataFrame, sentiment: str = None, top_n: int = 10) -> List[Tuple[str, int]]:
        """
        Extract top keywords from posts
        
        Args:
            df: DataFrame with text data
            sentiment: Filter by sentiment ('Positive', 'Negative', 'Neutral')
            top_n: Number of top keywords to return
        
        Returns:
            List of (keyword, count) tuples
        """
        # Filter by sentiment if specified
        if sentiment and 'sentiment' in df.columns:
            df = df[df['sentiment'] == sentiment]
        
        # Combine all text
        all_text = ' '.join(df['combined_text'].fillna('').tolist())
        all_text = all_text.lower()
        
        # Remove common stopwords
        stopwords = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'is', 'was', 'are', 'been', 'be', 'have',
            'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should',
            'may', 'might', 'can', 'this', 'that', 'these', 'those', 'i', 'you',
            'he', 'she', 'it', 'we', 'they', 'what', 'which', 'who', 'when',
            'where', 'why', 'how', 'all', 'each', 'every', 'both', 'few', 'more',
            'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own',
            'same', 'so', 'than', 'too', 'very'
        }
        
        # Extract words
        words = re.findall(r'\b[a-z]{3,}\b', all_text)
        words = [w for w in words if w not in stopwords]
        
        # Count frequencies
        from collections import Counter
        word_counts = Counter(words)
        
        return word_counts.most_common(top_n)
