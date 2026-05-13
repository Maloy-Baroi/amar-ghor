# house_management/apps/accounts/serializers.py
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from django.utils import timezone
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import Address, PasswordResetToken, UserProfile

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "email",
            "first_name",
            "last_name",
            "phone",
            "user_type",
            "is_active",
            "is_staff",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "is_staff", "created_at", "updated_at")


class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = (
            "id",
            "email",
            "password",
            "first_name",
            "last_name",
            "phone",
            "user_type",
        )
        read_only_fields = ("id",)

    @transaction.atomic
    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.full_clean(exclude=["password"])
        user.save()
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"
        read_only_fields = ("id", "created_at", "updated_at", "deleted_at")


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = "__all__"
        read_only_fields = ("id", "created_at", "updated_at", "deleted_at")


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Custom token serializer for login"""

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # Add custom claims if needed
        token["email"] = user.email
        token["first_name"] = user.first_name
        token["last_name"] = user.last_name
        return token

    def validate(self, attrs):
        # Allow authentication with both email and username
        username_field = User.USERNAME_FIELD
        user = None
        email = attrs.get(username_field)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            pass

        if user is None:
            self.fail(detail="Invalid email or password")

        password = attrs.get("password")
        user = authenticate(email=email, password=password)

        if user is None:
            self.fail(detail="Invalid email or password")

        if not user.is_active:
            self.fail(detail="User account is disabled")

        data = super().validate(attrs)
        data["user"] = {
            "id": user.id,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "phone": user.phone,
            "is_active": user.is_active,
            "is_staff": user.is_staff,
        }
        return data


class ForgotPasswordSerializer(serializers.Serializer):
    """Serializer for requesting password reset"""
    email = serializers.EmailField()

    def validate_email(self, value):
        try:
            User.objects.get(email=value)
        except User.DoesNotExist:
            raise serializers.ValidationError("No user found with this email address.")
        return value

    def save(self):
        email = self.validated_data['email']
        user = User.objects.get(email=email)
        
        # Create a password reset token
        reset_token = PasswordResetToken.objects.create(user=user)
        
        # TODO: Send email with reset token and link
        # Example: reset_url = f"{settings.FRONTEND_URL}/reset-password/?token={reset_token.token}"
        # send_mail(
        #     subject="Password Reset Request",
        #     message=f"Use this link to reset your password: {reset_url}",
        #     from_email=settings.DEFAULT_FROM_EMAIL,
        #     recipient_list=[email],
        # )
        
        return reset_token


class ResetPasswordSerializer(serializers.Serializer):
    """Serializer for resetting password with token"""
    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True, min_length=8)

    def validate_token(self, value):
        try:
            token_obj = PasswordResetToken.objects.get(token=value)
            if not token_obj.is_valid():
                raise serializers.ValidationError("Invalid or expired reset token.")
        except PasswordResetToken.DoesNotExist:
            raise serializers.ValidationError("Invalid reset token.")
        return value

    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        
        # Validate password strength
        try:
            validate_password(data['new_password'])
        except serializers.ValidationError as e:
            raise serializers.ValidationError({"new_password": e.messages})
        
        return data

    @transaction.atomic
    def save(self):
        token_value = self.validated_data['token']
        token_obj = PasswordResetToken.objects.get(token=token_value)
        user = token_obj.user
        
        # Update password
        user.set_password(self.validated_data['new_password'])
        user.save()
        
        # Mark token as used
        token_obj.is_used = True
        token_obj.save()
        
        return user


class ChangePasswordSerializer(serializers.Serializer):
    """Serializer for changing password while logged in"""
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True, min_length=8)

    def validate_old_password(self, value):
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError("Current password is incorrect.")
        return value

    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        
        if data['old_password'] == data['new_password']:
            raise serializers.ValidationError({"new_password": "New password must be different from the old password."})
        
        # Validate password strength
        try:
            validate_password(data['new_password'], user=self.context['request'].user)
        except serializers.ValidationError as e:
            raise serializers.ValidationError({"new_password": e.messages})
        
        return data

    @transaction.atomic
    def save(self):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user

