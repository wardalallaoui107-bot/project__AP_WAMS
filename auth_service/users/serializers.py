from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 'status', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        # Admins are approved by default if created via createsuperuser, but via API it's pending.
        # Actually, let's force default status to pending unless admin changes it later.
        user = User.objects.create_user(**validated_data)
        if user.role == 'admin':
            user.status = 'approved' # Superadmins should be approved
            user.save()
        return user
