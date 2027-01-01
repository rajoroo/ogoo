from django.db.models import (
    BooleanField,
    Case,
    F,
    Q,
    Value,
    When,
)

from orange.models import HrCandles


def supertrend_queryset(model_object):
    return model_object.objects.filter(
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
                for i in range(4)
            ],
            default=Value(False),
            output_field=BooleanField(),
        ),
        bullish=Case(
            When(
                Q(close_0__gt=F("sup_0")),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
        bearish=Case(
            When(
                Q(close_0__lt=F("sup_0")),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
        cross_below=Case(
            When(
                Q(close_0__lte=F("sup_0")),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
    )


def track_supertrend_queryset(model_object):
    return model_object.objects.annotate(
        crossed=Case(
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


def stochasticrsi_queryset(model_object):
    return model_object.objects.filter(
        is_fetched=True,
    ).annotate(
        cross_0=Case(
            When(
                Q(strsi_0__gte=80) & Q(strsi_1__lt=80),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
        cross_1=Case(
            When(
                Q(strsi_1__gte=80) & Q(strsi_2__lt=80),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
        cross_below=Case(
            When(
                Q(strsi_0__lte=20),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
    )


def stochastic_queryset(model_object):
    return model_object.objects.filter(
        is_fetched=True,
    ).annotate(
        cross_above_40=Case(
            When(
                Q(k_0__gte=50) & Q(k_1__lt=40),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
        cross_below=Case(
            When(
                Q(k_0__lte=50),
                then=Value(True),
            ),
            default=Value(False),
            output_field=BooleanField(),
        ),
    )
