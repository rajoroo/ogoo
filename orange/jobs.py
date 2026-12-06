from datetime import datetime, time

from django.utils import timezone

from orange.models import ConfigData, SupertrendHourly
from orange.tools import get_kite_client


def fetch_stock_data():
    print("start time:", datetime.now())
    now = datetime.now()

    if not (now.weekday() < 5 and time(9, 0) <= now.time() <= time(16, 0)):
        recs = SupertrendHourly.objects.filter(is_fetched=False)

        if now.minute < 20:
            print("Reset supertrend time:", datetime.now())
            SupertrendHourly.objects.all().update(is_fetched=False)

        if now.minute >= 20 and recs.exists():
            config_obj, _ = ConfigData.objects.get_or_create(name="access_token")
            if config_obj.value:
                kite = get_kite_client()

                for rec in recs:
                    print(rec.symbol, "Fetching stock data:", datetime.now())
                    rec.generate_result(kite)

                # Check remaining records
                if not SupertrendHourly.objects.filter(is_fetched=False).exists():
                    print("Report send")
