import io

import pandas as pd
from django.conf import settings
from kiteconnect import KiteConnect

from orange.models import ConfigData, HrCandles


def get_kite_client():
    """Returns a kite client object"""
    kite = KiteConnect(api_key=settings.ORANGE_API_KEY)
    config_obj, created = ConfigData.objects.get_or_create(name="access_token")
    if not created:
        kite.set_access_token(config_obj.value)
    return kite


def is_kite_session_valid(kite) -> bool:
    try:
        # Lightweight call to test token validity
        kite.profile()
        return True
    except exceptions.TokenException:
        # Raised if the token is expired, invalid, or logged out
        return False
    except Exception as e:
        # Handle network timeouts or other API errors separately
        print(f"Unexpected error checking session: {e}")
        return False


def upload_stock_list_file(csv_file, model_object):
    # Read CSV
    stream = io.StringIO(csv_file.read().decode("utf-8"))
    df = pd.read_csv(stream)

    # Remove duplicates and empty symbols
    symbols = df["Symbols"].dropna().unique().tolist()

    # Fetch NSE instruments
    kite = get_kite_client()
    nse = kite.instruments("NSE")

    # Create symbol-to-instrument dictionary
    instrument_map = {item["tradingsymbol"]: item["instrument_token"] for item in nse}

    # Prepare database objects
    configs = [
        model_object(
            symbol=symbol,
            instrument=instrument_map.get(symbol),
        )
        for symbol in symbols
    ]

    # Replace existing records
    model_object.objects.all().delete()

    model_object.objects.bulk_create(
        configs,
        batch_size=1000,
    )
