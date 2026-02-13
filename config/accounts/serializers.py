from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ("id", "email", "password", "role")

    def create(self, validated_data):
        email = validated_data["email"]

        # auto-generate username from email
        username = email.split("@")[0]

        return User.objects.create_user(
            username=username,
            email=email,
            password=validated_data["password"],
            role=validated_data.get("role", "member"),
        )
