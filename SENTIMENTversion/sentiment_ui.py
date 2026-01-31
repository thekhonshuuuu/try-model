"""
Sentiment Analysis UI
Streamlit interface for Reddit sentiment analysis
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

from sentiment.reddit_parser import parse_reddit_json, csv_to_dataframe, generate_sample_data, save_to_csv
from sentiment.sentiment_model import SentimentAnalyzer


def display_sentiment_analysis():
    """Main sentiment analysis interface"""
    
    st.subheader("🧠 Reddit Sentiment Analysis")
    
    st.info("""
    **Analyze r/nepalstock sentiment**
    
    Upload Reddit data as JSON or CSV, or use sample data to analyze market sentiment.
    """)
    
    # Initialize analyzer
    analyzer = SentimentAnalyzer()
    
    if not analyzer.initialized:
        st.warning("⚠️ Using fallback sentiment analysis (BERT not available)")
        st.caption("For better accuracy, install: `pip install transformers torch`")
    
    # Data source selection
    data_source = st.radio(
        "Select Data Source",
        ["📁 Upload File", "🧪 Use Sample Data"],
        horizontal=True
    )
    
    df = None
    
    if data_source == "📁 Upload File":
        uploaded_file = st.file_uploader(
            "Upload Reddit Data",
            type=['json', 'csv'],
            help="Upload Reddit JSON export or CSV file"
        )
        
        if uploaded_file:
            try:
                file_ext = uploaded_file.name.split('.')[-1].lower()
                
                with st.spinner("📥 Loading data..."):
                    if file_ext == 'json':
                        df = parse_reddit_json(uploaded_file)
                        st.success(f"✅ Loaded {len(df)} posts from JSON")
                    elif file_ext == 'csv':
                        df = csv_to_dataframe(uploaded_file)
                        st.success(f"✅ Loaded {len(df)} posts from CSV")
                
            except Exception as e:
                st.error(f"❌ Failed to load file: {str(e)}")
    
    else:
        # Use sample data
        if st.button("🧪 Generate Sample Data"):
            df = generate_sample_data()
            st.success(f"✅ Generated {len(df)} sample posts")
    
    # Analyze data if available
    if df is not None and not df.empty:
        
        # Analyze sentiment
        with st.spinner("🔄 Analyzing sentiment..."):
            df = analyzer.analyze_dataframe(df)
            summary = analyzer.get_sentiment_summary(df)
        
        st.markdown("---")
        
        # Display summary metrics
        st.subheader("📊 Sentiment Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Posts", summary['total_posts'])
        
        with col2:
            st.metric(
                "Positive",
                summary['positive'],
                f"{summary['positive_pct']:.1f}%"
            )
        
        with col3:
            st.metric(
                "Neutral",
                summary['neutral'],
                f"{summary['neutral_pct']:.1f}%"
            )
        
        with col4:
            st.metric(
                "Negative",
                summary['negative'],
                f"{summary['negative_pct']:.1f}%"
            )
        
        # Visualization tabs
        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 Distribution",
            "📈 Timeline",
            "🔤 Keywords",
            "📋 Data"
        ])
        
        with tab1:
            display_sentiment_distribution(summary, df)
        
        with tab2:
            display_sentiment_timeline(df)
        
        with tab3:
            display_keywords(df, analyzer)
        
        with tab4:
            display_data_table(df)
        
        # Export option
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("💾 Export Results to CSV"):
                try:
                    output_path = f"sentiment_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
                    save_to_csv(df, output_path)
                    st.success(f"✅ Exported to {output_path}")
                except Exception as e:
                    st.error(f"Export failed: {str(e)}")


def display_sentiment_distribution(summary, df):
    """Display sentiment distribution pie chart"""
    
    st.subheader("📊 Sentiment Distribution")
    
    # Pie chart
    fig = go.Figure(data=[go.Pie(
        labels=['Positive', 'Neutral', 'Negative'],
        values=[summary['positive'], summary['neutral'], summary['negative']],
        marker=dict(colors=['#28a745', '#6c757d', '#dc3545']),
        hole=0.4,
        textinfo='label+percent+value',
        textposition='outside'
    )])
    
    fig.update_layout(
        title="Overall Sentiment Distribution",
        height=400,
        showlegend=True
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Sentiment interpretation
    if summary['positive_pct'] > 50:
        st.success("🟢 **Bullish Sentiment** - Market appears optimistic")
    elif summary['negative_pct'] > 50:
        st.error("🔴 **Bearish Sentiment** - Market appears pessimistic")
    else:
        st.info("🟡 **Neutral Sentiment** - Market sentiment is mixed")


def display_sentiment_timeline(df):
    """Display sentiment over time"""
    
    st.subheader("📈 Sentiment Timeline")
    
    if 'date' not in df.columns:
        st.warning("Date information not available")
        return
    
    # Ensure date is datetime
    df['date'] = pd.to_datetime(df['date'])
    
    # Group by date and sentiment
    daily_sentiment = df.groupby([df['date'].dt.date, 'sentiment']).size().unstack(fill_value=0)
    
    # Create stacked area chart
    fig = go.Figure()
    
    if 'Positive' in daily_sentiment.columns:
        fig.add_trace(go.Scatter(
            x=daily_sentiment.index,
            y=daily_sentiment['Positive'],
            mode='lines',
            name='Positive',
            fill='tonexty',
            line=dict(color='#28a745')
        ))
    
    if 'Neutral' in daily_sentiment.columns:
        fig.add_trace(go.Scatter(
            x=daily_sentiment.index,
            y=daily_sentiment['Neutral'],
            mode='lines',
            name='Neutral',
            fill='tonexty',
            line=dict(color='#6c757d')
        ))
    
    if 'Negative' in daily_sentiment.columns:
        fig.add_trace(go.Scatter(
            x=daily_sentiment.index,
            y=daily_sentiment['Negative'],
            mode='lines',
            name='Negative',
            fill='tonexty',
            line=dict(color='#dc3545')
        ))
    
    fig.update_layout(
        title="Daily Sentiment Trend",
        xaxis_title="Date",
        yaxis_title="Number of Posts",
        height=400,
        hovermode='x unified'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Sentiment score over time
    if 'sentiment_score' in df.columns:
        fig2 = go.Figure()
        
        daily_score = df.groupby(df['date'].dt.date)['sentiment_score'].mean()
        
        fig2.add_trace(go.Scatter(
            x=daily_score.index,
            y=daily_score.values,
            mode='lines+markers',
            name='Avg Sentiment Score',
            line=dict(color='#667eea', width=3)
        ))
        
        fig2.update_layout(
            title="Average Sentiment Score Over Time",
            xaxis_title="Date",
            yaxis_title="Sentiment Score",
            height=350,
            yaxis=dict(range=[0, 1])
        )
        
        st.plotly_chart(fig2, use_container_width=True)


def display_keywords(df, analyzer):
    """Display keyword analysis"""
    
    st.subheader("🔤 Top Keywords")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**🟢 Bullish Keywords**")
        positive_keywords = analyzer.extract_keywords(df, sentiment='Positive', top_n=10)
        
        if positive_keywords:
            for word, count in positive_keywords:
                st.markdown(f"- **{word}** ({count})")
        else:
            st.caption("No positive keywords found")
    
    with col2:
        st.markdown("**🟡 Neutral Keywords**")
        neutral_keywords = analyzer.extract_keywords(df, sentiment='Neutral', top_n=10)
        
        if neutral_keywords:
            for word, count in neutral_keywords:
                st.markdown(f"- **{word}** ({count})")
        else:
            st.caption("No neutral keywords found")
    
    with col3:
        st.markdown("**🔴 Bearish Keywords**")
        negative_keywords = analyzer.extract_keywords(df, sentiment='Negative', top_n=10)
        
        if negative_keywords:
            for word, count in negative_keywords:
                st.markdown(f"- **{word}** ({count})")
        else:
            st.caption("No negative keywords found")
    
    # Word cloud-style bar chart
    st.markdown("---")
    st.markdown("**📊 Most Frequent Terms**")
    
    all_keywords = analyzer.extract_keywords(df, top_n=20)
    
    if all_keywords:
        words, counts = zip(*all_keywords)
        
        fig = go.Figure(data=[
            go.Bar(
                x=list(counts),
                y=list(words),
                orientation='h',
                marker=dict(color='#667eea')
            )
        ])
        
        fig.update_layout(
            title="Top 20 Keywords (All Sentiments)",
            xaxis_title="Frequency",
            yaxis_title="Keyword",
            height=500,
            yaxis=dict(autorange="reversed")
        )
        
        st.plotly_chart(fig, use_container_width=True)


def display_data_table(df):
    """Display raw data table"""
    
    st.subheader("📋 Analyzed Posts")
    
    # Filter options
    sentiment_filter = st.multiselect(
        "Filter by Sentiment",
        ['Positive', 'Neutral', 'Negative'],
        default=['Positive', 'Neutral', 'Negative']
    )
    
    filtered_df = df[df['sentiment'].isin(sentiment_filter)]
    
    # Display selected columns
    display_cols = ['date', 'title', 'sentiment', 'score']
    display_cols = [col for col in display_cols if col in filtered_df.columns]
    
    st.dataframe(
        filtered_df[display_cols].sort_values('date', ascending=False),
        use_container_width=True,
        height=400
    )
    
    # Show full post content on selection
    if len(filtered_df) > 0:
        st.markdown("---")
        st.markdown("**📖 View Post Details**")
        
        post_titles = filtered_df['title'].head(20).tolist()
        selected_title = st.selectbox("Select a post to view", post_titles)
        
        if selected_title:
            post = filtered_df[filtered_df['title'] == selected_title].iloc[0]
            
            with st.expander("View Full Post", expanded=True):
                st.markdown(f"**Title:** {post['title']}")
                st.markdown(f"**Date:** {post['date']}")
                st.markdown(f"**Sentiment:** {post['sentiment']}")
                if 'score' in post:
                    st.markdown(f"**Reddit Score:** {post['score']}")
                st.markdown("---")
                st.markdown(f"**Content:**\n\n{post.get('body', 'No content')}")
