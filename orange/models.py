from datetime import date, timedelta

import pandas as pd
from dateutil.relativedelta import relativedelta
from django.db import models

from orange.stock_utils import (
    heikin_ashi,
    heikin_ashi_stochastic,
    heikin_ashi_stochasticrsi,
    heikin_ashi_supertrend,
    heikin_ashi_vwap,
)


class ConfigData(models.Model):
    name = models.CharField(max_length=100, verbose_name="Name")
    value = models.CharField(
        max_length=100, verbose_name="Value", null=True, blank=True
    )


class CandleSticks(models.Model):
    created_date = models.DateField(verbose_name="Created Date", auto_now_add=True)
    updated_date = models.DateField(verbose_name="Updated Date", auto_now=True)
    symbol = models.CharField(max_length=50, verbose_name="Symbol")
    instrument = models.CharField(
        max_length=50, verbose_name="Instrument", null=True, blank=True
    )
    is_instrument_fetched = models.BooleanField(
        verbose_name="Is Instrument Fetched", default=False
    )
    is_fetched = models.BooleanField(verbose_name="Is Fetched", default=False)

    # Heikinashi
    close_0 = models.FloatField(verbose_name="Close 0", null=True, blank=True)
    close_1 = models.FloatField(verbose_name="Close 1", null=True, blank=True)
    close_2 = models.FloatField(verbose_name="Close 2", null=True, blank=True)
    close_3 = models.FloatField(verbose_name="Close 3", null=True, blank=True)
    close_4 = models.FloatField(verbose_name="Close 4", null=True, blank=True)
    close_5 = models.FloatField(verbose_name="Close 5", null=True, blank=True)
    close_6 = models.FloatField(verbose_name="Close 6", null=True, blank=True)
    close_7 = models.FloatField(verbose_name="Close 7", null=True, blank=True)
    close_8 = models.FloatField(verbose_name="Close 8", null=True, blank=True)
    close_9 = models.FloatField(verbose_name="Close 9", null=True, blank=True)

    # Supertrend
    sup_0 = models.FloatField(verbose_name="Supertrend 0", null=True, blank=True)
    sup_1 = models.FloatField(verbose_name="Supertrend 1", null=True, blank=True)
    sup_2 = models.FloatField(verbose_name="Supertrend 2", null=True, blank=True)
    sup_3 = models.FloatField(verbose_name="Supertrend 3", null=True, blank=True)
    sup_4 = models.FloatField(verbose_name="Supertrend 4", null=True, blank=True)
    sup_5 = models.FloatField(verbose_name="Supertrend 5", null=True, blank=True)
    sup_6 = models.FloatField(verbose_name="Supertrend 6", null=True, blank=True)
    sup_7 = models.FloatField(verbose_name="Supertrend 7", null=True, blank=True)
    sup_8 = models.FloatField(verbose_name="Supertrend 8", null=True, blank=True)
    sup_9 = models.FloatField(verbose_name="Supertrend 9", null=True, blank=True)

    # Stochastic
    k_0 = models.FloatField(verbose_name="K 0", null=True, blank=True)
    k_1 = models.FloatField(verbose_name="K 1", null=True, blank=True)
    k_2 = models.FloatField(verbose_name="K 2", null=True, blank=True)
    k_3 = models.FloatField(verbose_name="K 3", null=True, blank=True)
    k_4 = models.FloatField(verbose_name="K 4", null=True, blank=True)
    k_5 = models.FloatField(verbose_name="K 5", null=True, blank=True)
    k_6 = models.FloatField(verbose_name="K 6", null=True, blank=True)
    k_7 = models.FloatField(verbose_name="K 7", null=True, blank=True)
    k_8 = models.FloatField(verbose_name="K 8", null=True, blank=True)
    k_9 = models.FloatField(verbose_name="K 9", null=True, blank=True)
    d_0 = models.FloatField(verbose_name="D 0", null=True, blank=True)
    d_1 = models.FloatField(verbose_name="D 1", null=True, blank=True)
    d_2 = models.FloatField(verbose_name="D 2", null=True, blank=True)
    d_3 = models.FloatField(verbose_name="D 3", null=True, blank=True)
    d_4 = models.FloatField(verbose_name="D 4", null=True, blank=True)
    d_5 = models.FloatField(verbose_name="D 5", null=True, blank=True)
    d_6 = models.FloatField(verbose_name="D 6", null=True, blank=True)
    d_7 = models.FloatField(verbose_name="D 7", null=True, blank=True)
    d_8 = models.FloatField(verbose_name="D 8", null=True, blank=True)
    d_9 = models.FloatField(verbose_name="D 9", null=True, blank=True)

    # Stochastic RSI
    strsi_0 = models.FloatField(verbose_name="Stochastic RSI 0", null=True, blank=True)
    strsi_1 = models.FloatField(verbose_name="Stochastic RSI 1", null=True, blank=True)
    strsi_2 = models.FloatField(verbose_name="Stochastic RSI 2", null=True, blank=True)
    strsi_3 = models.FloatField(verbose_name="Stochastic RSI 3", null=True, blank=True)
    strsi_4 = models.FloatField(verbose_name="Stochastic RSI 4", null=True, blank=True)
    strsi_5 = models.FloatField(verbose_name="Stochastic RSI 5", null=True, blank=True)
    strsi_6 = models.FloatField(verbose_name="Stochastic RSI 6", null=True, blank=True)
    strsi_7 = models.FloatField(verbose_name="Stochastic RSI 7", null=True, blank=True)
    strsi_8 = models.FloatField(verbose_name="Stochastic RSI 8", null=True, blank=True)
    strsi_9 = models.FloatField(verbose_name="Stochastic RSI 9", null=True, blank=True)

    # RSI
    rsi_0 = models.FloatField(verbose_name="RSI 0", null=True, blank=True)
    rsi_1 = models.FloatField(verbose_name="RSI 1", null=True, blank=True)
    rsi_2 = models.FloatField(verbose_name="RSI 2", null=True, blank=True)
    rsi_3 = models.FloatField(verbose_name="RSI 3", null=True, blank=True)
    rsi_4 = models.FloatField(verbose_name="RSI 4", null=True, blank=True)
    rsi_5 = models.FloatField(verbose_name="RSI 5", null=True, blank=True)
    rsi_6 = models.FloatField(verbose_name="RSI 6", null=True, blank=True)
    rsi_7 = models.FloatField(verbose_name="RSI 7", null=True, blank=True)
    rsi_8 = models.FloatField(verbose_name="RSI 8", null=True, blank=True)
    rsi_9 = models.FloatField(verbose_name="RSI 9", null=True, blank=True)

    objects = models.Manager()

    class Meta:
        abstract = True

    def __str__(self):
        """String representation of trend"""
        return self.symbol

    def get_date(self):
        to_date = date.today()
        yesterday = to_date - timedelta(days=1)
        from_date = yesterday.replace(year=yesterday.year - 1)
        return from_date, to_date

    def get_duration(self):
        return "60minute"

    def generate_result(self, kite):
        from_date, to_date = self.get_date()
        duration = self.get_duration()
        try:
            historical_data = kite.historical_data(
                self.instrument, from_date, to_date, duration
            )
            df = pd.DataFrame(historical_data)
            df_ha = heikin_ashi(df)
            df_suptrend = heikin_ashi_supertrend(df_ha)
            df_stochastic = heikin_ashi_stochastic(df_ha)
            df_stochastic_rsi = heikin_ashi_stochasticrsi(df_ha)

            last_10_close = df_suptrend["HA_Close"].tail(10).iloc[::-1]
            close_dict = {
                f"close_{i}": round(value, 2) for i, value in enumerate(last_10_close)
            }

            last_10_sup = df_suptrend["HA_Supertrend"].tail(10).iloc[::-1]
            sup_dict = {
                f"sup_{i}": round(value, 2) for i, value in enumerate(last_10_sup)
            }

            last_10_stoch_k = df_stochastic["HA_K_Smooth"].tail(10).iloc[::-1]
            stoch_k_dict = {
                f"k_{i}": round(value, 2) for i, value in enumerate(last_10_stoch_k)
            }

            last_10_stoch_d = df_stochastic["HA_D"].tail(10).iloc[::-1]
            stoch_d_dict = {
                f"d_{i}": round(value, 2) for i, value in enumerate(last_10_stoch_d)
            }

            last_10_strsi = df_stochastic_rsi["StochRSI"].tail(10).iloc[::-1]
            strsi_dict = {
                f"strsi_{i}": round(value, 2) for i, value in enumerate(last_10_strsi)
            }

            last_10_rsi = df_stochastic_rsi["RSI"].tail(10).iloc[::-1]
            rsi_dict = {
                f"rsi_{i}": round(value, 2) for i, value in enumerate(last_10_rsi)
            }

            all_data = (
                close_dict
                | sup_dict
                | stoch_k_dict
                | stoch_d_dict
                | strsi_dict
                | rsi_dict
            )
            for attr, value in all_data.items():
                setattr(self, attr, value)
            self.is_fetched = True
            self.save()
        except Exception as e:
            print("---Fail---{}---{}".format(self.symbol, e))
            self.is_fetched = True
            self.save()
        return None


class M30Candles(CandleSticks):
    class Meta:
        ordering = ["symbol"]
        constraints = [
            models.UniqueConstraint(
                fields=["symbol"], name="%(app_label)s_%(class)s_unique_stock"
            )
        ]

    def get_date(self):
        to_date = date.today()
        from_date = to_date - timedelta(days=60)
        return from_date, to_date

    def get_duration(self):
        return "30minute"


class HrCandles(CandleSticks):
    class Meta:
        ordering = ["symbol"]
        constraints = [
            models.UniqueConstraint(
                fields=["symbol"], name="%(app_label)s_%(class)s_unique_stock"
            )
        ]

    def get_date(self):
        to_date = date.today()
        yesterday = to_date - timedelta(days=1)
        from_date = yesterday.replace(year=yesterday.year - 1)
        return from_date, to_date

    def get_duration(self):
        return "60minute"


class DayCandles(CandleSticks):
    class Meta:
        ordering = ["symbol"]
        constraints = [
            models.UniqueConstraint(
                fields=["symbol"], name="%(app_label)s_%(class)s_unique_stock"
            )
        ]

    def get_date(self):
        to_date = date.today()
        from_date = to_date - relativedelta(years=2)
        return from_date, to_date

    def get_duration(self):
        return "day"
