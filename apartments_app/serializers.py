from .models import *
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)
    confirm_password = serializers.CharField(write_only=True, required=True)
    class Meta:
        model = CustomUser
        fields = ['id','first_name','last_name','password','confirm_password',
                   'email', 'role', 'gender', 'phone_number', 'profile_picture']

        def validate(self, attrs):
            if attrs['password'] != attrs['confirm_password']:
                raise serializers.ValidationError({"password": "Password does not match"})
            return attrs