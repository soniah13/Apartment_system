from rest_framework import serializers
from .models import Apartment
import cloudinary.uploader


class ApartmentSerializer(serializers.ModelSerializer):

    image_file = serializers.ImageField(
        write_only=True,
        required=False
    )

    image_url = serializers.URLField(
        write_only=True,
        required=False
    )

    image = serializers.SerializerMethodField(
        read_only=True
    )

    landlord_name = serializers.CharField(
        source='landlord.get_full_name',
        read_only=True
    )

    manager_name = serializers.CharField(
        source='property_manager.get_full_name',
        read_only=True
    )

    class Meta:
        model = Apartment

        fields = [
            'id',
            'apartment_name',
            'description',
            'location',
            'address',
            'image',
            'image_file',
            'image_url',
            'landlord',
            'landlord_name',
            'property_manager',
            'manager_name',
            'is_published',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'landlord',
            'property_manager',
            'is_published',
            'created_at',
            'updated_at',
        ]

    def get_image(self, obj):
        if obj.image:
            return obj.image.url

        return None

    def validate(self, attrs):

        image_file = attrs.get('image_file')
        image_url = attrs.get('image_url')

        if image_file and image_url:
            raise serializers.ValidationError({
                'image': 'Provide either an image file or an image URL, not both.'
            })

        return attrs

    def create(self, validated_data):

        image_file = validated_data.pop(
            'image_file', None
        )

        image_url = validated_data.pop(
            'image_url', None
        )

        image_source = image_file or image_url

        if image_source:

            try:
                upload_result = cloudinary.uploader.upload(
                    image_source
                )

                validated_data['image'] = upload_result['public_id']

            except Exception:
                raise serializers.ValidationError({
                    'image': 'Failed to upload apartment image.'
                })

        return Apartment.objects.create(**validated_data)

    def update(self, instance, validated_data):

        image_file = validated_data.pop(
            'image_file', None
        )

        image_url = validated_data.pop(
            'image_url', None
        )

        image_source = image_file or image_url

        if image_source:

            try:
                upload_result = cloudinary.uploader.upload(
                    image_source
                )

                instance.image = upload_result['public_id']

            except Exception:
                raise serializers.ValidationError({
                    'image': 'Failed to upload apartment image.'
                })

        for key, value in validated_data.items():
            setattr(instance, key, value)

        instance.save()

        return instance