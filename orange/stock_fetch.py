from django.db.models import (
    BooleanField,
    Case,
    F,
    Q,
    Value,
    When,
)

from orange.models import FiveMinuteCandles, HourlyCandles


def supertrend_hourly_queryset():
    return HourlyCandles.objects.filter(
        is_fetched=True,
    ).annotate(
        cross_0=Case(
            When(
                Q(close_0__gt=F("sup_0")) & Q(close_1__lt=F("sup_1")),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
        cross_2=Case(
            *[
                When(
                    Q(**{f"close_{i}__gt": F(f"sup_{i}")})
                    & Q(**{f"close_{i + 1}__lt": F(f"sup_{i + 1}")}),
                    then=Value(True),
                )
                for i in range(3)
            ],
            default=Value(False),
            output_field=BooleanField(),
        ),
        cross_9=Case(
            *[
                When(
                    Q(**{f"close_{i}__gt": F(f"sup_{i}")})
                    & Q(**{f"close_{i + 1}__lt": F(f"sup_{i + 1}")}),
                    then=Value(True),
                )
                for i in range(9)
            ],
            default=Value(False),
            output_field=BooleanField(),
        ),
    )


def stoch_five_min_queryset():
    return FiveMinuteCandles.objects.filter(
        is_fetched=True,
    ).annotate(
        cross_above_50=Case(
            When(
                Q(k_0__gte=50) & Q(k_1__lt=50),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
        cross_below_50=Case(
            When(
                Q(k_0__lte=50) & Q(k_1__gt=50),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
        vwap_above=Case(
            When(
                Q(close_0__gt=F("vwap_0")),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
        vwap_below=Case(
            When(
                Q(close_0__lt=F("vwap_0")),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
    )
