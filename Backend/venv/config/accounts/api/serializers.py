from django.contrib.auth.password_validation import validate_password as django_validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers
from accounts.models import User


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)

    def validate_username(self, value):
        value = value.strip()
        if User.objects.filter(username__iexact=value, email_verified=True).exists():
            raise serializers.ValidationError("This username is already taken.")
        return value

    def validate_email(self, value):
        value = value.strip().lower()
        if User.objects.filter(email__iexact=value, email_verified=True).exists():
            raise serializers.ValidationError("This email is already registered.")
        return value

    def validate(self, attrs):
        temp_user = User(username=attrs['username'], email=attrs['email'])
        try:
            django_validate_password(attrs['password'], temp_user)
        except DjangoValidationError as e:
            raise serializers.ValidationError({'password': list(e.messages)})
        return attrs


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'bio', 'avatar', 'created_at']
        read_only_fields = ['id', 'username', 'email', 'role', 'created_at']


class UserAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'role', 'bio',
            'avatar', 'is_active', 'email_verified', 'created_at',
        ]
        read_only_fields = ['id', 'created_at', 'email_verified']



















# from django.contrib.auth.password_validation import validate_password
# from rest_framework import serializers
# from accounts.models import User
# from django.contrib.auth.password_validation import validate_password as django_validate_password
# from django.core.exceptions import ValidationError as DjangoValidationError


# class RegisterSerializer(serializers.Serializer):
#     username = serializers.CharField(max_length=150)
#     email = serializers.EmailField()
#     password = serializers.CharField(write_only=True, min_length=8)

#     def validate_username(self, value):
#         value = value.strip()
#         if User.objects.filter(username__iexact=value, email_verified=True).exists():
#             raise serializers.ValidationError("This username is already taken.")
#         return value

#     def validate_email(self, value):
#         value = value.strip().lower()
#         if User.objects.filter(email__iexact=value, email_verified=True).exists():
#             raise serializers.ValidationError("This email is already registered.")
#         return value

#     def validate_password(self, value):
#         try:
#             django_validate_password(value)
#         except DjangoValidationError as e:
#             raise serializers.ValidationError(list(e.messages))
#         return value
    
# class RegisterSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(
#         write_only=True,
#         min_length=8
#     )
#     class Meta:
#         model = User
#         fields = [
#             'username',
#             'email',
#             'password'
#         ]
#     def create(self, validated_data):
#         return User.objects.create_user(
#             username=validated_data['username'],
#             email=validated_data['email'],
#             password=validated_data['password'],
#             role='USER'
#         )

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = [
#             'id',
#             'username',
#             'email',
#             'role',
#             'bio',
#             'avatar',
#             'created_at',
#         ]
#         read_only_fields = [
#             'id',
#             'username',
#             'email',
#             'role',
#             'created_at',
#         ]

# class UserAdminSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = [
#             'id',
#             'username',
#             'email',
#             'role',
#             'bio',
#             'avatar',
#             'is_active',
#             'email_verified',
#             'created_at',
#         ]
#         read_only_fields = [
#             'id',
#             'created_at',
#             'email_verified',
#         ]