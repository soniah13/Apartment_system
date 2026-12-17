from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from rest_framework import serializers
import cloudinary.uploader



User = get_user_model()


class UserSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True,required=True)
    confirm_password = serializers.CharField(write_only=True,required=True)

    profile_picture_file = serializers.ImageField(write_only=True, required=False)
    profile_picture_url = serializers.URLField(source='profile_picture.url', write_only=True, required=False)
    profile_picture = serializers.SerializerMethodField(read_only=True)


   

    class Meta:
        model = User

        fields = [
            'id',
            'first_name',
            'last_name',
            'email',
            'password',
            'confirm_password',
            'role',
            'gender',
            'phone_number',
            'profile_picture_file',
            'profile_picture_url',
            'profile_picture'
        ]

        read_only_fields = ['id']
    def get_profile_picture(self, obj):
        if obj.profile_picture:
            return obj.profile_picture.url
        return None

    def validate(self, attrs):

        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError({
                'password': 'Passwords do not match.'
            })
        if (attrs.get('profile_picture_file') and attrs.get('profile_picture_url')) or (not attrs.get('profile_picture_file') and not attrs.get('profile_picture_url')):
            raise serializers.ValidationError({
                'profile_picture': 'Please provide either a profile picture file or a profile picture URL, but not both.'
            })

        return attrs


    def create(self, validated_data):

        validated_data.pop('confirm_password')

        password = validated_data.pop('password')

        image_file = validated_data.pop('profile_picture_file', None)
        image_url = validated_data.pop('profile_picture_url', None)

        try:
            group = Group.objects.get(name=validated_data.get('role', 'tenant'))
        except Group.DoesNotExist:
            raise serializers.ValidationError({
                'role': 'Invalid role specified.'
            })

        image_source = image_file or image_url
        upload_result = None

        if image_source:
            try:
                upload_result = cloudinary.uploader.upload(image_source)
            except Exception as e:
                raise serializers.ValidationError({
                    'profile_picture': 'Failed to upload profile picture.'
                })

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        if upload_result:
            user.profile_picture = upload_result['public_id']
            user.save(update_fields=['profile_picture'])

        # Get the group matching the user's role
        group = Group.objects.get(name=user.role)

        # Assign user to group
        user.groups.add(group)

        return user
