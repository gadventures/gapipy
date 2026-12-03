from .base import BaseModel


class EffectiveDays(BaseModel):
    """
    The span of days before a departure's start date during which a
    cancellation window applies. ``from_start_date`` is ``None`` when the
    window has no upper bound.
    """
    _as_is_fields = [
        'from_start_date',
        'to_start_date',
    ]


class FlexTierTermWindow(BaseModel):
    """
    One cancellation window on a FlexTier, expressed as percentages of the
    price that are refunded or returned as travel credit.
    """
    _price_fields = [
        'refund_percent',
        'travel_credit_percent',
    ]

    _model_fields = [
        ('effective_days', EffectiveDays),
    ]


class FlexTierTerm(BaseModel):
    _as_is_fields = [
        'lifetime_deposit_retention',
    ]

    _model_collection_fields = [
        ('windows', FlexTierTermWindow),
    ]


class CancellationTermWindow(FlexTierTermWindow):
    """
    One cancellation window on a CancellationTerm or FlexCancellationTerm.
    The window is resolved against the departure's start date, so the
    effective date bounds are populated.
    """
    _date_fields = [
        'effective_from_date',
        'effective_until_date',
    ]

    _date_time_fields_utc = [
        'effective_from_datetime_utc',
        'effective_until_datetime_utc',
    ]


class CancellationTermTerm(FlexTierTerm):
    _model_collection_fields = [
        ('windows', CancellationTermWindow),
    ]
