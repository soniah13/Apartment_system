from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from properties.models import Apartment



def setup_rbac():

    # Get all permissions for the Apartment model
    content_type = ContentType.objects.get_for_model(Apartment)

    # Get individual permissions
    view_all_properties = Permission.objects.get(
        codename='view_all_properties',
        content_type=content_type
    )

    add_property = Permission.objects.get(
        codename='add_property',
        content_type=content_type
    )

    change_property = Permission.objects.get(
        codename='change_property',
        content_type=content_type
    )

    delete_property = Permission.objects.get(
        codename='delete_property',
        content_type=content_type
    )

    publish_property = Permission.objects.get(
        codename='publish_property',
        content_type=content_type
    )


    #  TENANT GROUP

    tenant_group, created = Group.objects.get_or_create(
        name='tenant'
    )

    tenant_group.permissions.set([view_all_properties])

    print(f"Tenant group {'created' if created else 'updated'}")


    #  LANDLORD GROUP

    landlord_group, created = Group.objects.get_or_create(
        name='landlord'
    )

    landlord_group.permissions.set([
        add_property,
        change_property,
    ])

    print(f"Landlord group {'created' if created else 'updated'}")


    #  PROPERTY MANAGER GROUP

    manager_group, created = Group.objects.get_or_create(
        name='property_manager'
    )

    manager_group.permissions.set([
        view_all_properties,
        add_property,
        change_property,
        delete_property,
        publish_property,
    ])

    print(f"Property Manager group {'created' if created else 'updated'}")


    #  MAINTENANCE STAFF GROUP

    maintenance_group, created = Group.objects.get_or_create(
        name='maintenance_staff'
    )

    maintenance_group.permissions.set([
        view_all_properties,
    ])

    print(f"Maintenance Staff group {'created' if created else 'updated'}")


    #  DISPLAY GROUP PERMISSIONS

    print("\nRBAC setup completed successfully!")

    groups = [
        tenant_group,
        landlord_group,
        manager_group,
        maintenance_group
    ]

    for group in groups:

        print(f"\n{group.name.upper()}")

        for permission in group.permissions.all():
            print(f" - {permission.codename}")
