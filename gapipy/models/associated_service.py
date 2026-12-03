import logging

from future.utils import with_metaclass

from .base import BaseModel

from gapipy.utils import get_resource_class_from_resource_name

logger = logging.getLogger(__name__)


class HrefBasedServiceMeta(type):
    """
    Instantiate the Resource class named by the ``href`` in the data, as a
    stub, so the associated service can be fetched lazily. Falls back to the
    class being called when the data has no ``href``, the ``href`` has no
    resource segment, or the resource is not registered with gapipy.
    """
    def __call__(cls, *args, **kwargs):
        href = args[0].get('href', None) if args else None
        if href is None:
            return type.__call__(cls, *args, **kwargs)

        resource_name = cls.extract_service_resource_name(href)
        if resource_name is None:
            return type.__call__(cls, *args, **kwargs)

        try:
            new_class = get_resource_class_from_resource_name(resource_name)
        except KeyError:
            logger.debug(
                'No resource registered for "%s" (from href %s); '
                'using %s', resource_name, href, cls.__name__)
            return type.__call__(cls, *args, **kwargs)

        if 'stub' not in kwargs:
            kwargs['stub'] = True
        return type.__call__(new_class, *args, **kwargs)

    @classmethod
    def extract_service_resource_name(cls, href):
        """
        Extract the resource name from the href. This is used to determine
        which class to instantiate for a given service.
        """
        if not href:
            return None

        # The resource name is the second-to-last element in the path.
        parts = href.strip('/').split('/')
        if len(parts) < 2:
            return None

        return parts[-2]


class AssociatedService(with_metaclass(HrefBasedServiceMeta, BaseModel)):
    """
    Represent an associated service. Each service can be associated
    to other services within the same booking.
    """
    _as_is_fields = ['id', 'href']
