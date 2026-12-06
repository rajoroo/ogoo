from datetime import datetime, time
from html import escape

from django.utils import timezone

from orange.models import ConfigData, SupertrendHourly
from orange.stock_fetch import supertrend_hourly_queryset
from orange.telegram_util import send_telegram_message
from orange.tools import get_kite_client


def fetch_stock_data():
    print("start time:", datetime.now())
    now = datetime.now()

    if now.weekday() < 5 and time(9, 0) <= now.time() <= time(16, 0):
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
                    qs = supertrend_hourly_queryset()
                    cross_0_qs = qs.filter(cross_0=True).values_list(
                        "symbol", flat=True
                    )
                    message = "<b>Supertrend Cross 0</b>\n\n"
                    message += "\n".join(f"• {escape(symbol)}" for symbol in cross_0_qs)
                    cross_2_qs = qs.filter(cross_2=True).values_list(
                        "symbol", flat=True
                    )
                    message += "\n\n<b>Supertrend Cross 3</b>\n\n"
                    message += "\n".join(f"• {escape(symbol)}" for symbol in cross_2_qs)
                    cross_9_qs = qs.filter(cross_9=True).values_list(
                        "symbol", flat=True
                    )
                    message += "\n\n<b>Supertrend Cross 9</b>\n\n"
                    message += "\n".join(f"• {escape(symbol)}" for symbol in cross_9_qs)
                    send_telegram_message(message=message)
                    print("Report send")
