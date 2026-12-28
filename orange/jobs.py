from datetime import datetime, time
from html import escape

from django.utils import timezone

from orange.models import ConfigData, M30Candles, TrackM30Candles
from orange.stock_fetch import stochasticrsi_queryset, supertrend_queryset
from orange.telegram_util import send_telegram_message
from orange.tools import get_kite_client, is_kite_session_valid


def fetch_m30_stock_data():
    print("Fetch start time:", datetime.now())
    now = datetime.now()

    if now.weekday() < 5 and time(9, 0) <= now.time() <= time(16, 0):
        recs = M30Candles.objects.filter(is_fetched=False)

        if recs.exists():
            config_obj, _ = ConfigData.objects.get_or_create(name="access_token")
            if config_obj.value:
                send_telegram_message(message="start sending M30 Report")
                kite = get_kite_client()
                is_kite_valid = is_kite_session_valid(kite)

                if is_kite_valid:
                    for rec in recs:
                        print(rec.symbol, "Fetching stock data:", datetime.now())
                        rec.generate_result(kite)

                    # Check remaining records
                    if not M30Candles.objects.filter(is_fetched=False).exists():
                        qs = supertrend_queryset(M30Candles)
                        cross_0_qs = qs.filter(cross_0=True).values_list(
                            "symbol", flat=True
                        )
                        message = "<b>30 Minute Supertrend Cross 0</b>\n\n"
                        message += "\n".join(
                            f"• {escape(symbol)}" for symbol in cross_0_qs
                        )
                        cross_2_qs = qs.filter(cross_2=True).values_list(
                            "symbol", flat=True
                        )
                        message += "\n\n<b>30 Minute Supertrend Cross 3</b>\n\n"
                        message += "\n".join(
                            f"• {escape(symbol)}" for symbol in cross_2_qs
                        )
                        send_telegram_message(message=message)
                        print("Report send")


def reset_m30_stock_data():
    print("Reset start time:", datetime.now())
    now = datetime.now()
    if now.weekday() < 5 and time(9, 0) <= now.time() <= time(16, 0):
        recs = M30Candles.objects.filter(is_fetched=True)
        recs.update(is_fetched=False)
        send_telegram_message(message="Reset data")
        print("Report send")


def track_m30_stock_data():
    print("Fetch start time:", datetime.now())
    recs = TrackM30Candles.objects.all()
    if recs.exists():
        config_obj, _ = ConfigData.objects.get_or_create(name="access_token")
        if config_obj.value:
            kite = get_kite_client()
            is_kite_valid = is_kite_session_valid(kite)

            if is_kite_valid:
                for rec in recs:
                    print(rec.symbol, "Fetching stock data:", datetime.now())
                    rec.generate_result(kite)

                if not TrackM30Candles.objects.filter(is_fetched=False).exists():
                    # Supertrend below
                    sup_qs = supertrend_queryset(TrackM30Candles)
                    cross_below_sup_qs = sup_qs.filter(cross_below=True).values_list(
                        "symbol", flat=True
                    )
                    message = "<b>Track 30 Minute Supertrend Cross Below</b>\n\n"
                    message += "\n".join(
                        f"• {escape(symbol)}" for symbol in cross_below_sup_qs
                    )
                    # Stochastic below
                    strsi_qs = stochasticrsi_queryset(TrackM30Candles)
                    cross_below_strsi_qs = strsi_qs.filter(
                        cross_below=True
                    ).values_list("symbol", flat=True)
                    message += (
                        "\n\n<b>Track 30 Minute Stochastic RSI Cross Below</b>\n\n"
                    )
                    message += "\n".join(
                        f"• {escape(symbol)}" for symbol in cross_below_strsi_qs
                    )
                    send_telegram_message(message=message)
                    print("Report send")
