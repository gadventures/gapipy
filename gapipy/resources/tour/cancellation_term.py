from __future__ import unicode_literals

from gapipy.models import CancellationTermTerm
from gapipy.resources.base import Resource


class CancellationTerm(Resource):
    """
    The cancellation terms for a departure. Shares its id with the departure
    and is not listable.
    """
    _resource_name = "cancellation_terms"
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
    ]
