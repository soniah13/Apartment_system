from rest_framework.permissions import BasePermission


class HasPropertyPermission(BasePermission):

    def has_property_permission(self, request, view):

        permission = getattr(
            view,
            'required_permission',
            None
        )

        # If no permission was specified,
        # deny access by default.
        if not permission:
            return False

        return request.user.has_perm(
            f'properties.{permission}'
        )