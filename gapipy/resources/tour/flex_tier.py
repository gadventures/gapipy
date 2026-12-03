from __future__ import unicode_literals

from gapipy.models import FlexTierTerm
from gapipy.resources.base import Resource


class FlexTier(Resource):
    """
    A level of flexible cancellation cover, defining the refund and travel
    credit windows that FlexPlans of this tier apply.
    """
    _resource_name = "flex_tiers"

    _as_is_fields = [
        "id",
        "href",
        "name",
        "product_line",
    ]

    _date_time_fields_utc = [
        "date_created",
    ]

    _model_fields = [
        ("terms", FlexTierTerm),
    ]

    _resource_fields = [
        ("booking_company", "BookingCompany"),
    ]
