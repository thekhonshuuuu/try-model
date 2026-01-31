"""
Blog Module - Internal blog system for educational content and market updates
"""

import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime

BLOG_FILE = "blog_posts.json"

class BlogManager:
    """Manage blog posts with JSON storage"""
    
    def __init__(self, file_path=BLOG_FILE):
        self.file_path = file_path
        self.posts = self._load_posts()
    
    def _load_posts(self):
        """Load blog posts from JSON file"""
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r') as f:
                    return json.load(f)
            except:
                return []
        return self._get_default_posts()
    
    def _save_posts(self):
        """Save blog posts to JSON file"""
        try:
            with open(self.file_path, 'w') as f:
                json.dump(self.posts, f, indent=2)
            return True
        except Exception as e:
            st.error(f"Failed to save posts: {str(e)}")
            return False
    
    def add_post(self, title, category, content, author="Admin"):
        """Add a new blog post"""
        post = {
            'id': len(self.posts) + 1,
            'title': title,
            'category': category,
            'content': content,
            'author': author,
            'date': datetime.now().isoformat(),
            'views': 0
        }
        self.posts.insert(0, post)  # Add to beginning
        return self._save_posts()
    
    def get_posts_by_category(self, category=None):
        """Get posts filtered by category"""
        if category and category != "All":
            return [p for p in self.posts if p['category'] == category]
        return self.posts
    
    def get_post_by_id(self, post_id):
        """Get a specific post by ID"""
        for post in self.posts:
            if post['id'] == post_id:
                post['views'] += 1
                self._save_posts()
                return post
        return None
    
    def delete_post(self, post_id):
        """Delete a post by ID"""
        self.posts = [p for p in self.posts if p['id'] != post_id]
        return self._save_posts()
    
    def _get_default_posts(self):
        """Return default blog posts"""
        return [
            {
                'id': 1,
                'title': 'Understanding RSI: A Beginner\'s Guide',
                'category': 'Education',
                'content': '''# Understanding RSI (Relative Strength Index)

The Relative Strength Index (RSI) is one of the most popular momentum indicators in technical analysis. Here's what you need to know:

## What is RSI?

RSI measures the speed and magnitude of price changes, oscillating between 0 and 100.

## Key Levels

- **Above 70**: Overbought condition - potential selling opportunity
- **Below 30**: Oversold condition - potential buying opportunity
- **50**: Neutral zone

## How to Use RSI

1. **Identify Extremes**: Look for readings above 70 (overbought) or below 30 (oversold)
2. **Divergence**: When price makes new highs but RSI doesn't, it may signal reversal
3. **Support/Resistance**: RSI can form its own support and resistance levels

## Example Strategy

- Wait for RSI to drop below 30
- Confirm with other indicators (moving averages, volume)
- Enter when RSI crosses back above 30
- Set stop-loss below recent low

Remember: RSI works best when combined with other technical indicators!
''',
                'author': 'Trading Academy',
                'date': (datetime.now()).isoformat(),
                'views': 245
            },
            {
                'id': 2,
                'title': 'Market Volatility: How to Protect Your Portfolio',
                'category': 'Strategy',
                'content': '''# Navigating Market Volatility

Market volatility is inevitable. Here's how to protect your investments:

## Understanding Volatility

Volatility measures how much and how quickly prices change. High volatility = high risk and opportunity.

## Protection Strategies

### 1. Diversification
- Don't put all eggs in one basket
- Spread across sectors and asset classes
- Consider international exposure

### 2. Position Sizing
- Never risk more than 2% per trade
- Adjust position size based on volatility
- Use proper stop-losses

### 3. Hedging Techniques
- Consider inverse ETFs
- Use options for downside protection
- Maintain cash reserves

### 4. Stay Informed
- Monitor economic indicators
- Follow earnings reports
- Watch Federal Reserve announcements

## During High Volatility

- Avoid panic selling
- Look for quality stocks at discount
- Stick to your strategy
- Consider dollar-cost averaging

Remember: Volatility is temporary, but good companies endure!
''',
                'author': 'Risk Management Team',
                'date': (datetime.now()).isoformat(),
                'views': 189
            },
            {
                'id': 3,
                'title': 'Top 5 Candlestick Patterns Every Trader Should Know',
                'category': 'Education',
                'content': '''# Essential Candlestick Patterns

Master these five patterns to improve your trading decisions:

## 1. Doji

**What it looks like**: Small body, long wicks on both sides

**What it means**: Indecision in the market. Potential reversal signal when at trend extremes.

## 2. Hammer

**What it looks like**: Small body at top, long lower wick

**What it means**: Bullish reversal pattern after downtrend. Buyers pushed price back up.

## 3. Engulfing Pattern

**Bullish Engulfing**: Large green candle completely engulfs previous red candle

**Bearish Engulfing**: Large red candle completely engulfs previous green candle

**What it means**: Strong reversal signal

## 4. Morning Star / Evening Star

**Morning Star**: Three-candle bullish reversal (down candle, small candle, up candle)

**Evening Star**: Three-candle bearish reversal (up candle, small candle, down candle)

**What it means**: Significant trend reversal

## 5. Shooting Star

**What it looks like**: Small body at bottom, long upper wick

**What it means**: Bearish reversal after uptrend. Sellers pushed price down.

## Using Patterns Effectively

- Always confirm with volume
- Look for patterns at key support/resistance levels
- Combine with other indicators
- Practice on historical charts

Start recognizing these patterns, and you'll improve your entry and exit timing!
''',
                'author': 'Technical Analysis Team',
                'date': (datetime.now()).isoformat(),
                'views': 312
            }
        ]


def display_blog_section():
    """Display blog section in Streamlit"""
    st.header("📘 Learning Center & Blog")
    
    blog_manager = BlogManager()
    
    # Sidebar for blog management
    st.sidebar.markdown("---")
    st.sidebar.subheader("📝 Blog Options")
    
    view_mode = st.sidebar.radio(
        "Select View",
        ["📚 Read Articles", "✍️ Write New Post"]
    )
    
    if view_mode == "✍️ Write New Post":
        display_blog_editor(blog_manager)
    else:
        display_blog_list(blog_manager)


def display_blog_editor(blog_manager):
    """Display blog post editor"""
    st.subheader("✍️ Create New Blog Post")
    
    with st.form("new_blog_post"):
        title = st.text_input("Post Title", placeholder="e.g., Understanding Moving Averages")
        
        category = st.selectbox(
            "Category",
            ["Education", "Strategy", "Market Update", "Analysis", "News"]
        )
        
        author = st.text_input("Author Name", value="Admin")
        
        st.markdown("**Post Content** (Markdown supported)")
        content = st.text_area(
            "Content",
            height=400,
            placeholder="Write your post here... You can use Markdown formatting:\n\n# Heading\n## Subheading\n**bold** *italic*\n- Bullet point"
        )
        
        submitted = st.form_submit_button("📤 Publish Post", type="primary")
        
        if submitted:
            if title and content:
                if blog_manager.add_post(title, category, content, author):
                    st.success("✅ Post published successfully!")
                    st.balloons()
                else:
                    st.error("Failed to publish post")
            else:
                st.error("Please fill in all required fields")
    
    # Preview section
    if content:
        st.markdown("---")
        st.subheader("📖 Preview")
        with st.container():
            st.markdown(f"# {title if title else 'Your Title Here'}")
            st.caption(f"By {author if author else 'Author'} | Category: {category}")
            st.markdown(content)


def display_blog_list(blog_manager):
    """Display list of blog posts"""
    
    # Filter options
    col1, col2 = st.columns([3, 1])
    
    with col1:
        search_term = st.text_input("🔍 Search posts", placeholder="Search by title...")
    
    with col2:
        category_filter = st.selectbox(
            "Category",
            ["All", "Education", "Strategy", "Market Update", "Analysis", "News"]
        )
    
    # Get filtered posts
    posts = blog_manager.get_posts_by_category(category_filter)
    
    # Apply search filter
    if search_term:
        posts = [p for p in posts if search_term.lower() in p['title'].lower()]
    
    # Display post count
    st.markdown(f"**{len(posts)}** articles found")
    st.markdown("---")
    
    # Display posts
    if not posts:
        st.info("No articles found. Try adjusting your filters or create a new post!")
        return
    
    for post in posts:
        with st.container():
            col1, col2 = st.columns([4, 1])
            
            with col1:
                st.markdown(f"### {post['title']}")
                st.caption(f"📅 {format_date(post['date'])} | 📂 {post['category']} | 👤 {post['author']} | 👁️ {post['views']} views")
                
                # Show preview of content (first 200 chars)
                preview = post['content'][:200] + "..." if len(post['content']) > 200 else post['content']
                st.write(preview)
            
            with col2:
                if st.button(f"Read More", key=f"read_{post['id']}"):
                    st.session_state[f"viewing_post_{post['id']}"] = True
            
            # Show full post if selected
            if st.session_state.get(f"viewing_post_{post['id']}", False):
                with st.expander("📖 Full Article", expanded=True):
                    st.markdown(post['content'])
                    
                    col_a, col_b = st.columns([1, 5])
                    with col_a:
                        if st.button("✖️ Close", key=f"close_{post['id']}"):
                            st.session_state[f"viewing_post_{post['id']}"] = False
                            st.rerun()
            
            st.markdown("---")


def format_date(date_string):
    """Format ISO date string to readable format"""
    try:
        dt = datetime.fromisoformat(date_string)
        return dt.strftime('%B %d, %Y')
    except:
        return date_string
