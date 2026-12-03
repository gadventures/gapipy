from __future__ import unicode_literals

from gapipy.models import EffectiveDays
from gapipy.models.base import BaseModel
from gapipy.resources.base import Resource


class ServiceCancellationTermWindow(BaseModel):
    """
    One cancellation window on a ServiceCancellationTerm, expressed as the
    amounts refunded or returned as travel credit for the service.
    """
    _price_fields = [
        "refund_amount",
        "travel_credit_amount",
    ]

    _date_fields = [
        "effective_from_date",
        "effective_until_date",
    ]

    _date_time_fields_utc = [
        "effective_from_datetime_utc",
        "effective_until_datetime_utc",
    ]

    _model_fields = [
        ("effective_days", EffectiveDays),
    ]


class ServiceCancellationTerm(Resource):
    """
    The cancellation terms applied to a booked service, with the refund and
    travel credit amounts resolved for that service's price. Shares its id
    with the service.
    """
    _resource_name = "service_cancellation_terms"
    _is_listable = False

    _as_is_fields = [
        "id",
        "href",
        "terms",
    ]

    _price_fields = [
        "total_gross_amount",
        "lifetime_deposit_amount",
        "refundable_amount",
    ]

    _date_time_fields_utc = [
        "date_created",
    ]

    _model_collection_fields = [
        ("windows", ServiceCancellationTermWindow),
    ]

    _resource_fields = [
        ("departure_service", "DepartureService"),
    ]
