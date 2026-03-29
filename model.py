
import yfinance as yf
import numpy as np

def predict_signal(ticker):
    df = yf.download(ticker, period="3y")
    df["returns"] = df["Close"].pct_change()

    price = df["Close"].iloc[-1]
    mean = df["Close"].mean()
    vol = df["returns"].std()

    score = (price - mean) / (vol + 1e-6)

    return {
        "ticker": ticker,
        "price": float(price),
        "score": float(score),
        "signal": "BUY" if score < 0 else "HOLD"
    }
