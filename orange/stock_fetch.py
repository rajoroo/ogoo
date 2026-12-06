from django.db.models import (
    Q,
    F,
    Case,
    When,
    Value,
    BooleanField,
)
from orange.models import SupertrendHourly


def supertrend_hourly_queryset():
    return (
        SupertrendHourly.objects.filter(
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
    )
