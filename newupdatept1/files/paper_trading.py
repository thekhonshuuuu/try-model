"""
Paper Trading Module - Simulated stock trading with virtual capital
"""

import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime
import yfinance as yf

TRADING_FILE = "paper_trades.json"
INITIAL_CAPITAL = 100000  # ₹1,00,000

class PaperTradingSystem:
    """Manage paper trading portfolio and transactions"""
    
    def __init__(self, file_path=TRADING_FILE):
        self.file_path = file_path
        self.data = self._load_data()
    
    def _load_data(self):
        """Load trading data from JSON file"""
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r') as f:
                    return json.load(f)
            except:
                return self._initialize_data()
        return self._initialize_data()
    
    def _initialize_data(self):
        """Initialize trading data structure"""
        return {
            'cash': INITIAL_CAPITAL,
            'portfolio': {},  # ticker: {quantity, avg_price, purchase_dates}
            'transactions': [],  # List of all trades
            'created_at': datetime.now().isoformat()
        }
    
    def _save_data(self):
        """Save trading data to JSON file"""
        try:
            with open(self.file_path, 'w') as f:
                json.dump(self.data, f, indent=2)
            return True
        except Exception as e:
            st.error(f"Failed to save data: {str(e)}")
            return False
    
    def get_current_price(self, ticker):
        """Get current stock price from yfinance"""
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period='1d')
            if not hist.empty:
                return hist['Close'].iloc[-1]
            return None
        except:
            return None
    
    def buy_stock(self, ticker, quantity, price=None):
        """Execute a buy order"""
        if price is None:
            price = self.get_current_price(ticker)
            if price is None:
                return False, "Could not fetch current price"
        
        total_cost = price * quantity
        
        # Check if enough cash
        if total_cost > self.data['cash']:
            return False, f"Insufficient funds. Need ${total_cost:.2f}, have ${self.data['cash']:.2f}"
        
        # Update cash
        self.data['cash'] -= total_cost
        
        # Update portfolio
        if ticker in self.data['portfolio']:
            portfolio = self.data['portfolio'][ticker]
            total_quantity = portfolio['quantity'] + quantity
            total_cost_all = (portfolio['avg_price'] * portfolio['quantity']) + (price * quantity)
            portfolio['avg_price'] = total_cost_all / total_quantity
            portfolio['quantity'] = total_quantity
            portfolio['purchase_dates'].append(datetime.now().isoformat())
        else:
            self.data['portfolio'][ticker] = {
                'quantity': quantity,
                'avg_price': price,
                'purchase_dates': [datetime.now().isoformat()]
            }
        
        # Record transaction
        self.data['transactions'].append({
            'type': 'BUY',
            'ticker': ticker,
            'quantity': quantity,
            'price': price,
            'total': total_cost,
            'date': datetime.now().isoformat()
        })
        
        self._save_data()
        return True, f"Successfully bought {quantity} shares of {ticker} at ${price:.2f}"
    
    def sell_stock(self, ticker, quantity, price=None):
        """Execute a sell order"""
        if ticker not in self.data['portfolio']:
            return False, f"You don't own any shares of {ticker}"
        
        portfolio = self.data['portfolio'][ticker]
        
        if quantity > portfolio['quantity']:
            return False, f"Cannot sell {quantity} shares. You only own {portfolio['quantity']} shares"
        
        if price is None:
            price = self.get_current_price(ticker)
            if price is None:
                return False, "Could not fetch current price"
        
        total_revenue = price * quantity
        
        # Update cash
        self.data['cash'] += total_revenue
        
        # Update portfolio
        portfolio['quantity'] -= quantity
        
        if portfolio['quantity'] == 0:
            del self.data['portfolio'][ticker]
        
        # Record transaction
        self.data['transactions'].append({
            'type': 'SELL',
            'ticker': ticker,
            'quantity': quantity,
            'price': price,
            'total': total_revenue,
            'date': datetime.now().isoformat()
        })
        
        self._save_data()
        return True, f"Successfully sold {quantity} shares of {ticker} at ${price:.2f}"
    
    def get_portfolio_value(self):
        """Calculate total portfolio value"""
        total = self.data['cash']
        
        for ticker, holdings in self.data['portfolio'].items():
            current_price = self.get_current_price(ticker)
            if current_price:
                total += holdings['quantity'] * current_price
        
        return total
    
    def get_portfolio_summary(self):
        """Get portfolio summary with current prices"""
        summary = []
        
        for ticker, holdings in self.data['portfolio'].items():
            current_price = self.get_current_price(ticker)
            if current_price:
                quantity = holdings['quantity']
                avg_price = holdings['avg_price']
                current_value = quantity * current_price
                cost_basis = quantity * avg_price
                pnl = current_value - cost_basis
                pnl_pct = (pnl / cost_basis) * 100 if cost_basis > 0 else 0
                
                summary.append({
                    'Ticker': ticker,
                    'Quantity': quantity,
                    'Avg Price': avg_price,
                    'Current Price': current_price,
                    'Current Value': current_value,
                    'P&L': pnl,
                    'P&L %': pnl_pct
                })
        
        return pd.DataFrame(summary)
    
    def reset_portfolio(self):
        """Reset portfolio to initial state"""
        self.data = self._initialize_data()
        self._save_data()
        return True


def display_paper_trading():
    """Display paper trading interface"""
    st.header("💸 Paper Trading Simulator")
    
    # Initialize trading system
    trading_system = PaperTradingSystem()
    
    # Display portfolio overview
    st.markdown("---")
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    cash = trading_system.data['cash']
    portfolio_value = trading_system.get_portfolio_value()
    invested = portfolio_value - cash
    total_pnl = portfolio_value - INITIAL_CAPITAL
    pnl_pct = (total_pnl / INITIAL_CAPITAL) * 100
    
    with col1:
        st.metric("💵 Available Cash", f"${cash:,.2f}")
    
    with col2:
        st.metric("📊 Invested Amount", f"${invested:,.2f}")
    
    with col3:
        st.metric("💼 Total Portfolio Value", f"${portfolio_value:,.2f}")
    
    with col4:
        st.metric("📈 Total P&L", f"${total_pnl:,.2f}", f"{pnl_pct:.2f}%")
    
    st.markdown("---")
    
    # Create tabs
    tab1, tab2, tab3 = st.tabs(["🛒 Trade", "📊 Portfolio", "📜 History"])
    
    with tab1:
        display_trading_interface(trading_system)
    
    with tab2:
        display_portfolio(trading_system)
    
    with tab3:
        display_transaction_history(trading_system)
    
    # Reset button at the bottom
    st.markdown("---")
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        if st.button("🔄 Reset Portfolio", type="secondary", use_container_width=True):
            if st.session_state.get('confirm_reset', False):
                trading_system.reset_portfolio()
                st.success("Portfolio reset successfully!")
                st.session_state['confirm_reset'] = False
                st.rerun()
            else:
                st.session_state['confirm_reset'] = True
                st.warning("Click again to confirm reset")


def display_trading_interface(trading_system):
    """Display buy/sell interface"""
    st.subheader("🛒 Execute Trade")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 BUY")
        
        with st.form("buy_form"):
            buy_ticker = st.text_input("Stock Ticker", key="buy_ticker", placeholder="e.g., AAPL").upper()
            buy_quantity = st.number_input("Quantity", min_value=1, value=10, step=1, key="buy_qty")
            
            # Show current price
            if buy_ticker:
                current_price = trading_system.get_current_price(buy_ticker)
                if current_price:
                    st.info(f"Current Price: ${current_price:.2f}")
                    total_cost = current_price * buy_quantity
                    st.info(f"Total Cost: ${total_cost:.2f}")
                else:
                    st.warning("Could not fetch price")
            
            buy_submit = st.form_submit_button("🛒 Buy Stock", type="primary", use_container_width=True)
            
            if buy_submit:
                if buy_ticker:
                    success, message = trading_system.buy_stock(buy_ticker, buy_quantity)
                    if success:
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
                else:
                    st.error("Please enter a ticker symbol")
    
    with col2:
        st.markdown("### 📉 SELL")
        
        # Get available stocks
        available_stocks = list(trading_system.data['portfolio'].keys())
        
        if not available_stocks:
            st.info("You don't own any stocks yet. Buy some first!")
        else:
            with st.form("sell_form"):
                sell_ticker = st.selectbox("Select Stock", available_stocks, key="sell_ticker")
                
                max_qty = trading_system.data['portfolio'][sell_ticker]['quantity']
                sell_quantity = st.number_input(
                    f"Quantity (Max: {max_qty})", 
                    min_value=1, 
                    max_value=max_qty, 
                    value=min(10, max_qty), 
                    step=1, 
                    key="sell_qty"
                )
                
                # Show current price
                current_price = trading_system.get_current_price(sell_ticker)
                if current_price:
                    st.info(f"Current Price: ${current_price:.2f}")
                    total_revenue = current_price * sell_quantity
                    st.info(f"Total Revenue: ${total_revenue:.2f}")
                
                sell_submit = st.form_submit_button("💰 Sell Stock", type="primary", use_container_width=True)
                
                if sell_submit:
                    success, message = trading_system.sell_stock(sell_ticker, sell_quantity)
                    if success:
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)


def display_portfolio(trading_system):
    """Display current portfolio holdings"""
    st.subheader("📊 Current Holdings")
    
    if not trading_system.data['portfolio']:
        st.info("Your portfolio is empty. Start trading to build your portfolio!")
        return
    
    portfolio_df = trading_system.get_portfolio_summary()
    
    if not portfolio_df.empty:
        # Format the dataframe
        styled_df = portfolio_df.style.format({
            'Avg Price': '${:.2f}',
            'Current Price': '${:.2f}',
            'Current Value': '${:.2f}',
            'P&L': '${:.2f}',
            'P&L %': '{:.2f}%'
        })
        
        st.dataframe(styled_df, use_container_width=True, height=400)
        
        # Portfolio allocation chart
        st.markdown("---")
        st.subheader("📊 Portfolio Allocation")
        
        import plotly.express as px
        
        fig = px.pie(
            portfolio_df, 
            values='Current Value', 
            names='Ticker',
            title='Portfolio Distribution by Value',
            hole=0.4
        )
        st.plotly_chart(fig, use_container_width=True)


def display_transaction_history(trading_system):
    """Display transaction history"""
    st.subheader("📜 Transaction History")
    
    transactions = trading_system.data['transactions']
    
    if not transactions:
        st.info("No transactions yet. Start trading to see your history!")
        return
    
    # Reverse to show most recent first
    transactions_df = pd.DataFrame(reversed(transactions))
    
    # Format the dataframe
    transactions_df['date'] = pd.to_datetime(transactions_df['date']).dt.strftime('%Y-%m-%d %H:%M')
    
    # Color code based on type
    def color_type(val):
        color = 'green' if val == 'BUY' else 'red'
        return f'background-color: {color}; color: white'
    
    styled_df = transactions_df.style.format({
        'price': '${:.2f}',
        'total': '${:.2f}'
    }).applymap(color_type, subset=['type'])
    
    st.dataframe(styled_df, use_container_width=True, height=500)
    
    # Summary statistics
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    total_trades = len(transactions)
    buy_trades = len([t for t in transactions if t['type'] == 'BUY'])
    sell_trades = len([t for t in transactions if t['type'] == 'SELL'])
    
    with col1:
        st.metric("Total Trades", total_trades)
    with col2:
        st.metric("Buy Orders", buy_trades)
    with col3:
        st.metric("Sell Orders", sell_trades)
