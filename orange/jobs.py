from datetime import datetime, time
from html import escape

from django.utils import timezone

from orange.models import ConfigData, HrCandles, TrackHrCandles
from orange.stock_fetch import (
    stochastic_queryset,
    stochasticrsi_queryset,
    supertrend_queryset,
)
from orange.telegram_util import send_telegram_message
from orange.tools import get_kite_client, is_kite_session_valid


def fetch_hourly_stock_data():
    print("Fetch start time:", datetime.now())
    model_object = HrCandles
    recs = model_object.objects.all()
    if recs.exists():
        config_obj, _ = ConfigData.objects.get_or_create(name="access_token")
        if config_obj.value:
            model_object.objects.all().update(is_fetched=False)
            message = "<i>---Fetch Hourly Report---</i>"
            kite = get_kite_client()
            is_kite_valid = is_kite_session_valid(kite)

            if is_kite_valid:
                for rec in recs:
                    rec.generate_result(kite)

                if not model_object.objects.filter(is_fetched=False).exists():
                    qs = supertrend_queryset(model_object)
                    cross_0_qs = qs.filter(cross_0=True).values_list(
                        "symbol", flat=True
                    )
                    message += "\n\n<b>Hourly Supertrend Cross 0</b>\n\n"
                    message += "\n".join(f"• {escape(symbol)}" for symbol in cross_0_qs)
                    cross_2_qs = qs.filter(cross_2=True).values_list(
                        "symbol", flat=True
                    )
                    message += "\n\n<b>Hourly Supertrend Cross 3</b>\n\n"
                    message += "\n".join(f"• {escape(symbol)}" for symbol in cross_2_qs)
                    print("Report send", datetime.now())
            message += "\n\n<i>---Send Fetched hourly Report---</i>"
            send_telegram_message(message=message)


def track_hourly_stock_data():
    print("Track start time:", datetime.now())
    model_object = TrackHrCandles
    recs = model_object.objects.all()
    if recs.exists():
        config_obj, _ = ConfigData.objects.get_or_create(name="access_token")
        if config_obj.value:
            model_object.objects.all().update(is_fetched=False)
            message = "<i>---Track Hourly Report---</i>"
            kite = get_kite_client()
            is_kite_valid = is_kite_session_valid(kite)

            if is_kite_valid:
                for rec in recs:
                    rec.generate_result(kite)

                if not model_object.objects.filter(is_fetched=False).exists():
                    # Supertrend below
                    sup_qs = supertrend_queryset(model_object)
                    cross_below_sup_qs = sup_qs.filter(cross_below=True).values_list(
                        "symbol", flat=True
                    )
                    message += "\n\n<b>Track Hourly Supertrend Cross Below</b>\n\n"
                    message += "\n".join(
                        f"• {escape(symbol)}" for symbol in cross_below_sup_qs
                    )
                    # Stochastic RSI below 20
                    strsi_qs = stochasticrsi_queryset(model_object)
                    cross_below_strsi_qs = strsi_qs.filter(
                        cross_below=True
                    ).values_list("symbol", flat=True)
                    message += "\n\n<b>Track Hourly Stochastic RSI Cross Below</b>\n\n"
                    message += "\n".join(
                        f"• {escape(symbol)}" for symbol in cross_below_strsi_qs
                    )
                    # Stochastic below 50
                    st_qs = stochastic_queryset(model_object)
                    cross_below_st_qs = st_qs.filter(cross_below=True).values_list(
                        "symbol", flat=True
                    )
                    message += "\n\n<b>Track Hourly Stochastic K Cross Below</b>\n\n"
                    message += "\n".join(
                        f"• {escape(symbol)}" for symbol in cross_below_st_qs
                    )
                    print("Report send", datetime.now())
            message += "\n\n<i>---Send Tracked Hourly Report---</i>"
            send_telegram_message(message=message)
