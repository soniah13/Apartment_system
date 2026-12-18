from .models import Apartment


def has_property_permission(user, permission):

    app_label = Apartment._meta.app_label

    return user.has_perm(
        f'{app_label}.{permission}'
    )