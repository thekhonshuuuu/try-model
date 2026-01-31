"""
CSV Loader Module - Load and process historical stock data from CSV files
Supports NEPSE transaction format and standard OHLC format
"""

import streamlit as st
import pandas as pd
import tempfile
import plotly.graph_objects as go


# ======================================================
# CSV DATA LOADER
# ======================================================
class CSVDataLoader:
    def __init__(self):
        self.data = None
        self.metadata = {}

    # --------------------------------------------------
    # NEPSE TRANSACTION FORMAT
    # --------------------------------------------------
    def load_nepse_format(self, file_path):
        try:
            df = pd.read_csv(file_path, header=None)

            # Remove header row if present
            if not str(df.iloc[0, 1]).isdigit():
                df = df.iloc[1:].reset_index(drop=True)

            df.columns = [
                'Index', 'Date_Id', 'Symbol', 'Buyer', 'Seller',
                'Quantity', 'Rate', 'Amount', 'Trans_No'
            ]

            # Enforce numeric columns
            for col in ['Date_Id', 'Quantity', 'Rate', 'Amount']:
                df[col] = pd.to_numeric(df[col], errors='coerce')

            # Clean symbols
            df['Symbol'] = df['Symbol'].astype(str).str.strip()

            df = df.dropna(subset=['Date_Id', 'Rate', 'Symbol'])
            df = df[df['Symbol'].str.lower() != 'nan']

            # Generate trading dates
            df['Date'] = self._generate_nepse_dates(df)

            # Aggregate to OHLCV
            rows = []
            for (date, symbol), g in df.groupby(['Date', 'Symbol']):
                rows.append({
                    'Date': date,
                    'Symbol': symbol,
                    'Open': g['Rate'].iloc[0],
                    'High': g['Rate'].max(),
                    'Low': g['Rate'].min(),
                    'Close': g['Rate'].iloc[-1],
                    'Volume': g['Quantity'].sum(),
                    'Turnover': g['Amount'].sum()
                })

            result = pd.DataFrame(rows).sort_values('Date')

            self.data = result
            self.metadata = {
                'format': 'NEPSE',
                'symbols': sorted(result['Symbol'].unique()),
                'date_range': (result['Date'].min(), result['Date'].max()),
                'total_records': len(result)
            }

            return result

        except Exception as e:
            st.error(f"NEPSE load error: {e}")
            return None

    # --------------------------------------------------
    # STANDARD OHLC FORMAT
    # --------------------------------------------------
    def load_standard_ohlcv(self, file_path):
        try:
            df = pd.read_csv(file_path)

            if 'Date' not in df.columns:
                st.error("OHLC CSV must contain a 'Date' column")
                return None

            # Clean date column (.csv bug fix)
            df['Date'] = (
                df['Date']
                .astype(str)
                .str.replace('.csv', '', regex=False)
                .str.strip()
            )

            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
            df = df.dropna(subset=['Date'])

            for col in ['Open', 'High', 'Low', 'Close', 'Volume']:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors='coerce')

            df = df.dropna(subset=['Open', 'High', 'Low', 'Close'])
            df = df.sort_values('Date')
            df.set_index('Date', inplace=True)

            self.data = df
            self.metadata = {
                'format': 'Standard OHLCV',
                'date_range': (df.index.min(), df.index.max()),
                'total_records': len(df)
            }

            return df

        except Exception as e:
            st.error(f"OHLC load error: {e}")
            return None

    # --------------------------------------------------
    # HELPERS
    # --------------------------------------------------
    def _generate_nepse_dates(self, df):
        unique_ids = sorted(df['Date_Id'].unique())
        start_date = pd.to_datetime("2008-01-01")

        date_map = {
            date_id: start_date + pd.Timedelta(days=i)
            for i, date_id in enumerate(unique_ids)
        }

        return df['Date_Id'].map(date_map)

    def get_available_symbols(self):
        if self.data is None or 'Symbol' not in self.data.columns:
            return []
        return sorted(self.data['Symbol'].astype(str).unique())

    def filter_by_symbol(self, symbol):
        # Only applies to NEPSE data
        if 'Symbol' not in self.data.columns:
            return self.data.copy()

        df = self.data[self.data['Symbol'] == symbol].copy()
        df.drop(columns=['Symbol'], inplace=True)

        if 'Date' in df.columns:
            df.set_index('Date', inplace=True)

        return df


# ======================================================
# STREAMLIT UI
# ======================================================
def display_csv_loader():
    st.header("📊 CSV Historical Data Loader")

    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
    if not uploaded_file:
        return

    with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
        tmp.write(uploaded_file.getvalue())
        file_path = tmp.name

    loader = CSVDataLoader()

    fmt = st.radio(
        "Select CSV Format",
        ["NEPSE Transaction Format", "Standard OHLCV"],
        horizontal=True
    )

    if st.button("📂 Load Data", type="primary"):
        with st.spinner("Loading CSV..."):
            if fmt == "NEPSE Transaction Format":
                df = loader.load_nepse_format(file_path)
            else:
                df = loader.load_standard_ohlcv(file_path)

            if df is not None:
                st.session_state['csv_data'] = df
                st.session_state['csv_loader'] = loader
                st.session_state['csv_metadata'] = loader.metadata
                st.success("CSV loaded successfully")

    if 'csv_data' in st.session_state:
        display_loaded_data()


def display_loaded_data():
    df = st.session_state['csv_data']
    loader = st.session_state['csv_loader']
    meta = st.session_state['csv_metadata']

    st.subheader("📈 Data Summary")
    st.write(meta)

    tab1, tab2, tab3 = st.tabs(["Preview", "Chart", "Analysis"])

    with tab1:
        st.dataframe(df.head(200), use_container_width=True)

    with tab2:
        display_csv_visualization(df, loader)

    with tab3:
        display_csv_analysis(df, loader)


def display_csv_visualization(df, loader):
    if 'Symbol' in df.columns and df['Symbol'].nunique() > 1:
        symbol = st.selectbox("Symbol", loader.get_available_symbols())
        df = loader.filter_by_symbol(symbol)

    fig = go.Figure(go.Candlestick(
        x=df.index,
        open=df['Open'],
        high=df['High'],
        low=df['Low'],
        close=df['Close']
    ))

    fig.update_layout(height=600, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)


def display_csv_analysis(df, loader):
    if 'Symbol' in df.columns and df['Symbol'].nunique() > 1:
        symbol = st.selectbox("Symbol", loader.get_available_symbols())
        df = loader.filter_by_symbol(symbol)

    df['Returns'] = df['Close'].pct_change() * 100

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Avg Close", f"{df['Close'].mean():.2f}")
    c2.metric("Volatility", f"{df['Returns'].std():.2f}%")
    c3.metric("Max Close", f"{df['Close'].max():.2f}")
    c4.metric("Min Close", f"{df['Close'].min():.2f}")
