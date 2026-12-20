import numpy as np
import pandas as pd


def heikin_ashi(df):
    ha = df.copy()

    ha["HA_Close"] = (df["open"] + df["high"] + df["low"] + df["close"]) / 4

    ha["HA_Open"] = 0.0

    # Initial HA Open
    ha.iloc[0, ha.columns.get_loc("HA_Open")] = (
        df["open"].iloc[0] + df["close"].iloc[0]
    ) / 2

    # Calculate remaining HA Open values
    for i in range(1, len(ha)):
        ha.iloc[i, ha.columns.get_loc("HA_Open")] = (
            ha["HA_Open"].iloc[i - 1] + ha["HA_Close"].iloc[i - 1]
        ) / 2

    ha["HA_High"] = ha[["high", "HA_Open", "HA_Close"]].max(axis=1)

    ha["HA_Low"] = ha[["low", "HA_Open", "HA_Close"]].min(axis=1)

    return ha


def heikin_ashi_supertrend(df, period=7, multiplier=3):
    df = heikin_ashi(df)

    # Use Heikin Ashi OHLC
    high = df["HA_High"]
    low = df["HA_Low"]
    close = df["HA_Close"]

    previous_close = close.shift(1)

    # True Range
    tr = pd.concat(
        [high - low, abs(high - previous_close), abs(low - previous_close)], axis=1
    ).max(axis=1)

    # ATR
    atr = tr.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()

    df["HA_ATR"] = atr

    hl2 = (high + low) / 2

    upper = hl2 + multiplier * atr
    lower = hl2 - multiplier * atr

    final_upper = upper.copy()
    final_lower = lower.copy()

    for i in range(1, len(df)):
        if pd.isna(atr.iloc[i]) or pd.isna(atr.iloc[i - 1]):
            continue

        if (
            upper.iloc[i] < final_upper.iloc[i - 1]
            or close.iloc[i - 1] > final_upper.iloc[i - 1]
        ):
            final_upper.iloc[i] = upper.iloc[i]
        else:
            final_upper.iloc[i] = final_upper.iloc[i - 1]

        if (
            lower.iloc[i] > final_lower.iloc[i - 1]
            or close.iloc[i - 1] < final_lower.iloc[i - 1]
        ):
            final_lower.iloc[i] = lower.iloc[i]
        else:
            final_lower.iloc[i] = final_lower.iloc[i - 1]

    # Supertrend direction
    direction = pd.Series(np.nan, index=df.index)

    supertrend = pd.Series(np.nan, index=df.index)

    for i in range(len(df)):
        if pd.isna(atr.iloc[i]):
            continue

        if i == 0 or pd.isna(direction.iloc[i - 1]):
            direction.iloc[i] = 1

        elif direction.iloc[i - 1] == 1:
            direction.iloc[i] = -1 if close.iloc[i] < final_lower.iloc[i] else 1

        else:
            direction.iloc[i] = 1 if close.iloc[i] > final_upper.iloc[i] else -1

        if direction.iloc[i] == 1:
            supertrend.iloc[i] = final_lower.iloc[i]
        else:
            supertrend.iloc[i] = final_upper.iloc[i]

    df["HA_Supertrend"] = supertrend

    df["Direction"] = direction.map({1: "Bullish", -1: "Bearish"})

    # Buy/Sell signals
    df["Signal"] = ""

    df.loc[(direction == 1) & (direction.shift(1) == -1), "Signal"] = "BUY"

    df.loc[(direction == -1) & (direction.shift(1) == 1), "Signal"] = "SELL"

    return df


def heikin_ashi_stochastic(df, k_period=14, d_period=3):
    df = df.copy()

    lowest_low = df["HA_Low"].rolling(window=k_period).min()
    highest_high = df["HA_High"].rolling(window=k_period).max()

    df["HA_K"] = ((df["HA_Close"] - lowest_low) / (highest_high - lowest_low)) * 100

    # Slow %K
    df["HA_K_Smooth"] = df["HA_K"].rolling(d_period).mean()

    # Slow %D
    df["HA_D"] = df["HA_K_Smooth"].rolling(d_period).mean()
    return df


def heikin_ashi_stochasticrsi(df, column="HA_Close", period=14, smooth_k=3, smooth_d=3):
    # Calculate RSI
    delta = df[column].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()

    avg_loss = loss.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()

    rs = avg_gain / avg_loss

    df["RSI"] = 100 - (100 / (1 + rs))

    # Handle zero loss
    df.loc[(avg_loss == 0) & (avg_gain > 0), "RSI"] = 100

    # Calculate Stochastic RSI
    rsi_min = df["RSI"].rolling(period).min()
    rsi_max = df["RSI"].rolling(period).max()

    denominator = rsi_max - rsi_min

    df["StochRSI"] = ((df["RSI"] - rsi_min) / denominator.replace(0, np.nan)) * 100

    # Calculate %K and %D
    df["StochRSI_K"] = df["StochRSI"].rolling(smooth_k).mean()
    df["StochRSI_D"] = df["StochRSI_K"].rolling(smooth_d).mean()

    return df


def heikin_ashi_vwap(df):
    df = df.copy()

    df["Typical_Price"] = (df["HA_High"] + df["HA_Low"] + df["HA_Close"]) / 3

    df["TP_Volume"] = df["Typical_Price"] * df["volume"]

    df["Date"] = df["date"].dt.date

    grouped = df.groupby("Date")

    df["HA_VWAP"] = grouped["TP_Volume"].cumsum() / grouped["volume"].cumsum()
    return df
