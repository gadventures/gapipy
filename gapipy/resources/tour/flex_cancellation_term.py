from __future__ import unicode_literals

from gapipy.models import CancellationTermTerm
from gapipy.resources.base import Resource

from .flex_plan import FlexPlan


class FlexCancellationTerm(Resource):
    """
    The cancellation terms a FlexPlan applies to its departure. Shares its id
    with the flex plan and is not listable.
    """
    _resource_name = "flex_cancellation_terms"
    _is_listable = False

    _as_is_fields = [
        "id",
        "href",
        "name",
        "terms_url",
    ]

    _model_fields = [
        ("terms", CancellationTermTerm),
    ]

    _resource_fields = [
        ("departure", "Departure"),
        ("booking_company", "BookingCompany"),
        ("flex_plan", FlexPlan),
    ]
