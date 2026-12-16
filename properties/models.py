from django.conf import settings
from django.db import models
from cloudinary.models import CloudinaryField


class Apartment(models.Model):
    apartment_name = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    image = CloudinaryField('Property Image', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=False)
    property_manager = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True,
                                         blank=True,related_name='managed_apartments',default=None)
    landlord = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE, related_name='owned_apartments', default=None)

    def __str__(self):
        return self.apartment_name