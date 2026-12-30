import os
from dotenv import load_dotenv
from massive import RESTClient

load_dotenv(override = True)
MASSIVE_API_KEY = os.getenv("MASSIVE_API_KEY")

client = RESTClient(api_key = MASSIVE_API_KEY)

def _get_last_trade(client: RESTClient, ticker: str) -> float:
    return float(client.get_last_trade(ticker).price)

def _snapshot(client: RESTClient, ticker: str) -> float:
    snapshot = client.get_snapshot_ticker("symbol", ticker)
    return float(snapshot.min.close or snapshot.prev_day.close)

def _prev_day_close(client: RESTClient, ticker: str) -> float:
    return float(client.get_previous_close_agg(ticker)[0].close)

price_methods = [_get_last_trade, _snapshot, _prev_day_close]
plan_tier = 0

# Defining Tools

def get_share_price(ticker: str) -> float | str:
    """Get the price of a share args: ticker: str - The ticker symbol of the share"""
    try:
        return get_price(ticker)
    except Exception as e:
        return f"Failed to get price for {ticker}: {e}"

def get_price(ticker: str) -> float:
    """Get the price of a share args: ticker: str - The ticker symbol of the share"""
    global plan_tier
    client = RESTClient(api_key = MASSIVE_API_KEY)
    
    for tier in range(plan_tier, len(price_methods)):
        try: 
            price = price_methods[tier](client, ticker)
            plan_tier = tier
            return price
        except Exception as e:
            continue

    raise Exception(f"Failed to get price for {ticker}")

def get_market_status() -> bool:
    """Check if the market is open or closed args: None returns: bool - True if the market is open, False if the market is closed"""
    client = RESTClient(api_key = MASSIVE_API_KEY)
    try:
        return client.get_market_status().market == "open"
    except Exception as e:
        return f"Failed to get market status: {e}"

def get_market_hours() -> str:
    """Get the market hours args: None returns: str - The market hours"""
    client = RESTClient(api_key = MASSIVE_API_KEY)
    try:
        return client.get_market_hours().hours
    except Exception as e:
        return f"Failed to get market hours: {e}"

def get_market_holidays() -> list[str] | str:
    """Get the market holidays args: None returns: list[str] - The market holidays"""
    client = RESTClient(api_key = MASSIVE_API_KEY)
    try:
        return client.get_market_holidays().holidays
    except Exception as e:
        return f"Failed to get market holidays: {e}"
