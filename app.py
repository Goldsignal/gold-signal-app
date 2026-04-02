import yfinance as yf
import pandas_ta as ta

# Page Config
st.set_page_config(page_title="XAUUSD Live Signals", layout="wide")
st.title("⭐️ XAUUSD (Gold) Live Trading Signal")

# 1. Fetch Data (Free from Yahoo Finance)
# 'GC=F' is the symbol for Gold Futures (XAUUSD equivalent)
gold_data = yf.download(tickers='GC=F', period='2d', interval='1m')

if not gold_data.empty:
    # 2. Add Technical Indicators
    gold_data['EMA_fast'] = ta.ema(gold_data['Close'], length=9)
    gold_data['EMA_slow'] = ta.ema(gold_data['Close'], length=21)
    gold_data['RSI'] = ta.rsi(gold_data['Close'], length=14)

    # Get latest values
    current_price = gold_data['Close'].iloc[-1]
    rsi_val = gold_data['RSI'].iloc[-1]
    ema_f = gold_data['EMA_fast'].iloc[-1]
    ema_s = gold_data['EMA_slow'].iloc[-1]

    # 3. Logic for Buy/Sell
    if ema_f > ema_s and rsi_val < 70:
        signal = "BUY"
        color = "#00FF00" # Green
    elif ema_f < ema_s and rsi_val > 30:
        signal = "SELL"
        color = "#FF0000" # Red
    else:
        signal = "NEUTRAL (Wait)"
        color = "#FFA500" # Orange

    # 4. Display to User
    st.markdown(f"<h1 style='text-align: center; color: {color};'>{signal}</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    col1.metric("Live Price", f"${current_price:,.2f}")
    col2.metric("RSI Strength", f"{rsi_val:.2f}")

    st.write("---")
    st.write("Note: This app refreshes every time you reload the page. For 100% accuracy, manual confirmation is always required.")
