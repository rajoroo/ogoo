import io

import pandas as pd
from django.conf import settings
from kiteconnect import KiteConnect

from orange.models import ConfigData, FiveMinuteCandles, HourlyCandles

MODEL_NAME: dict = {"hourly": HourlyCandles, "five_min": FiveMinuteCandles}


def get_kite_client():
    """Returns a kite client object"""
    kite = KiteConnect(api_key=settings.ORANGE_API_KEY)
    config_obj, created = ConfigData.objects.get_or_create(name="access_token")
    if not created:
        kite.set_access_token(config_obj.value)
    return kite


def upload_stock_list_file(csv_file, model_name):
    stream = io.StringIO(csv_file.read().decode("utf-8"))
    df = pd.read_csv(stream)
    model_object = MODEL_NAME.get(model_name, False)
    if not model_object:
        raise Exception("Model name not found")

    model_object.objects.all().delete()

    configs = [
        model_object(
            symbol=row["Symbols"],
        )
        for index, row in df.iterrows()
    ]
    model_object.objects.bulk_create(configs)
