from __future__ import unicode_literals

from gapipy.models import EffectiveDays
from gapipy.models.base import BaseModel
from gapipy.resources.base import Resource
from gapipy.utils import get_resource_class_from_resource_name


class ServiceCancellationTermTerms(BaseModel):
    """
    The published terms a service's amounts were resolved from. ``terms`` is
    a stub of the resource named by ``type``: a CancellationTerm for
    ``cancellation_terms`` or a FlexCancellationTerm for
    ``flex_cancellation_terms``. An unrecognised ``type`` leaves ``terms``
    as the raw dict.
    """
    def __init__(self, data, **kwargs):
        self._as_is_fields = ['type']
        self._resource_fields = []
        try:
            resource_cls = get_resource_class_from_resource_name(data.get('type'))
        except KeyError:
            self._as_is_fields = self._as_is_fields + ['terms']
        else:
            self._resource_fields = [('terms', resource_cls)]
        super(ServiceCancellationTermTerms, self).__init__(data, **kwargs)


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
    travel credit amounts resolved for that service's price. Keyed by the id
    of the service the terms cover: a FlexPlanService's ``cancellation_terms``
    reference carries the id of the departure service the plan covers, not
    the flex plan service's own id.
    """
    _resource_name = "service_cancellation_terms"
    _is_listable = False

    _as_is_fields = [
        "id",
        "href",
    ]

    _model_fields = [
        ("terms", ServiceCancellationTermTerms),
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
