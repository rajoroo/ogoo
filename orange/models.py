from datetime import date, timedelta

import pandas as pd
from django.db import models

from orange.stock_utils import heikin_ashi, heikin_ashi_supertrend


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

    class Meta:
        abstract = True


class SupertrendHourly(CandleSticks):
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

    objects = models.Manager()

    class Meta:
        ordering = ["symbol"]
        constraints = [
            models.UniqueConstraint(
                fields=["symbol"], name="%(app_label)s_%(class)s_unique_stock"
            )
        ]

    def __str__(self):
        """String representation of trend"""
        return self.symbol

    def generate_result(self, kite):
        to_date = date.today()
        yesterday = to_date - timedelta(days=1)
        from_date = yesterday.replace(year=yesterday.year - 1)
        try:
            historical_data = kite.historical_data(
                self.instrument, from_date, to_date, "60minute"
            )
            df = pd.DataFrame(historical_data)
            df_ha = heikin_ashi(df)
            df_suptrend = heikin_ashi_supertrend(df_ha)

            last_10_close = df_suptrend["HA_Close"].tail(10).iloc[::-1]
            close_dict = {
                f"close_{i}": round(value, 2) for i, value in enumerate(last_10_close)
            }

            last_10_sup = df_suptrend["HA_Supertrend"].tail(10).iloc[::-1]
            sup_dict = {
                f"sup_{i}": round(value, 2) for i, value in enumerate(last_10_sup)
            }
            all_data = close_dict | sup_dict
            for attr, value in all_data.items():
                setattr(self, attr, value)
            self.is_fetched = True
            self.save()
        except Exception:
            print("---Fail---{}".format(self.symbol))
            self.is_fetched = True
            self.save()
        return None
