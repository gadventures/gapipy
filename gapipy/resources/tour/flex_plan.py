from __future__ import unicode_literals

from gapipy.models.room import Room
from gapipy.resources.base import Resource

from .flex_tier import FlexTier


class FlexPlan(Resource):
    """
    A flexible cancellation product sold as an add-on to a departure. Not
    listable; reach one through ``Departure.addons`` or by id.
    """
    _resource_name = "flex_plans"
    _is_listable = False

    _as_is_fields = [
        "id",
        "href",
        "name",
        "product_line",
        "sku",
        "type",
        "sub_type",
        "availability",
    ]

    _model_collection_fields = [
        ("rooms", Room),
    ]

    _date_fields = [
        "finish_date",
    ]

    _date_time_fields_utc = [
        "date_created",
    ]

    _resource_fields = [
        ("booking_company", "BookingCompany"),
        ("departure", "Departure"),
        ("flex_tier", FlexTier),
        ("flex_cancellation_terms", "FlexCancellationTerm"),
    ]
