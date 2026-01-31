"""
Reddit Data Parser
Converts Reddit JSON to CSV format for sentiment analysis
"""

import json
import pandas as pd
from datetime import datetime


def parse_reddit_json(json_file):
    """
    Parse Reddit JSON export to structured DataFrame
    
    Args:
        json_file: File-like object or path to JSON
    
    Returns:
        pd.DataFrame with columns: date, title, body, score
    """
    try:
        # Load JSON
        if isinstance(json_file, str):
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        else:
            data = json.load(json_file)
        
        # Handle different JSON structures
        if isinstance(data, dict):
            # Check for posts key
            if 'data' in data:
                posts = data['data']
            elif 'posts' in data:
                posts = data['posts']
            else:
                posts = [data]
        elif isinstance(data, list):
            posts = data
        else:
            raise ValueError("Unsupported JSON structure")
        
        # Extract relevant fields
        parsed_data = []
        
        for post in posts:
            # Handle nested structures
            if 'data' in post:
                post = post['data']
            
            parsed_data.append({
                'date': extract_date(post),
                'title': post.get('title', ''),
                'body': post.get('selftext', '') or post.get('body', ''),
                'score': post.get('score', 0),
                'author': post.get('author', 'unknown'),
                'subreddit': post.get('subreddit', 'nepalstock'),
                'num_comments': post.get('num_comments', 0)
            })
        
        df = pd.DataFrame(parsed_data)
        
        # Convert date to datetime
        df['date'] = pd.to_datetime(df['date'], errors='coerce')
        
        # Remove rows with missing dates or content
        df = df.dropna(subset=['date'])
        df = df[(df['title'].str.len() > 0) | (df['body'].str.len() > 0)]
        
        # Sort by date
        df = df.sort_values('date', ascending=False)
        
        return df
        
    except Exception as e:
        raise ValueError(f"Failed to parse Reddit JSON: {str(e)}")


def extract_date(post):
    """Extract date from various Reddit date formats"""
    
    # Try created_utc (Unix timestamp)
    if 'created_utc' in post:
        return datetime.fromtimestamp(post['created_utc'])
    
    # Try created (Unix timestamp)
    if 'created' in post:
        return datetime.fromtimestamp(post['created'])
    
    # Try date string
    if 'date' in post:
        return post['date']
    
    # Default to now
    return datetime.now()


def csv_to_dataframe(csv_file):
    """
    Load Reddit data from CSV
    
    Args:
        csv_file: Path to CSV file or file-like object
    
    Returns:
        pd.DataFrame
    """
    try:
        df = pd.read_csv(csv_file)
        
        # Ensure required columns exist
        required_cols = ['date', 'title', 'body', 'score']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # Convert date
        df['date'] = pd.to_datetime(df['date'], errors='coerce')
        df = df.dropna(subset=['date'])
        
        return df
        
    except Exception as e:
        raise ValueError(f"Failed to load CSV: {str(e)}")


def save_to_csv(df, output_path):
    """
    Save DataFrame to CSV
    
    Args:
        df: DataFrame to save
        output_path: Output file path
    """
    try:
        df.to_csv(output_path, index=False, encoding='utf-8')
        return True
    except Exception as e:
        raise ValueError(f"Failed to save CSV: {str(e)}")


def generate_sample_data():
    """
    Generate sample Reddit data for testing
    
    Returns:
        pd.DataFrame with sample posts
    """
    sample_posts = [
        {
            'date': datetime.now(),
            'title': 'NABIL stock showing strong bullish momentum',
            'body': 'Technical indicators suggest continued upward trend. Volume is increasing.',
            'score': 15,
            'author': 'trader123',
            'subreddit': 'nepalstock',
            'num_comments': 8
        },
        {
            'date': datetime.now(),
            'title': 'Market crash incoming? Thoughts?',
            'body': 'Seeing bearish signals across multiple stocks. What do you think?',
            'score': -5,
            'author': 'bearish_trader',
            'subreddit': 'nepalstock',
            'num_comments': 23
        },
        {
            'date': datetime.now(),
            'title': 'Banking sector looks stable',
            'body': 'Good fundamentals and steady growth. Long-term buy.',
            'score': 10,
            'author': 'value_investor',
            'subreddit': 'nepalstock',
            'num_comments': 5
        },
        {
            'date': datetime.now(),
            'title': 'NEPSE index reaches new high!',
            'body': 'Great day for the market. Most stocks in green.',
            'score': 25,
            'author': 'bull_market',
            'subreddit': 'nepalstock',
            'num_comments': 15
        },
        {
            'date': datetime.now(),
            'title': 'Risk management tips for NEPSE traders',
            'body': 'Always set stop losses. Diversify your portfolio.',
            'score': 8,
            'author': 'risk_manager',
            'subreddit': 'nepalstock',
            'num_comments': 12
        }
    ]
    
    return pd.DataFrame(sample_posts)
