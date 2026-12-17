# from django.contrib.auth.models import Group, Permission
# from django.contrib.contenttypes.models import ContentType
# from properties.models import Apartment


# def assign_role_permissions(groups=None):

#     content_type = ContentType.objects.get_for_model(Apartment)
#     permissions = Permission.objects.filter(content_type=content_type)

#     view_apt = permissions.get(codename='view_apartment')
#     add_apt = permissions.get(codename='add_apartment')
#     change_apt = permissions.get(codename='change_apartment')
#     delete_apt = permissions.get(codename='delete_apartment')
#     publish_prop = permissions.get(codename='publish_property')

#     # Reset and apply exact permissions per role from your table
#     groups['tenant'].permissions.set([view_apt])
#     groups['landlord'].permissions.set([view_apt, add_apt, change_apt])
#     groups['property_manager'].permissions.set([
#         view_apt,
#         add_apt,
#         change_apt,
#         delete_apt,
#         publish_prop,
#     ])
#     groups['maintenance_staff'].permissions.set([view_apt])

#     print("\nRBAC permissions assigned successfully.")
#     for role, group in groups.items():
#         print(f"\n{role.capitalize()}:")
#         for perm in group.permissions.all():
#             print(f"  - {perm.codename}")