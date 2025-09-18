from django.contrib.auth.models import User
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate
from .models import Note

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password", "password2"]

    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError("Passwords does not match")
        
        return attrs
    
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email is defined to another user. Use another email.")
        
        return value
    
    def create(self, validated_data):
        validated_data.pop("password2")
        password = validated_data.pop('password')

        user = User.objects.create(**validated_data)
        user.set_password(password)

        user.save()

        return user

class UserLoginSerialization(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)


    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')


        if username and password:
            user = authenticate(
                request=self.context.get('request'),
                username = username,
                password = password
            )

            if not user:
                raise serializers.ValidationError("Unable to login user with the credentials provided.", code='authorization')
        
        else:

            raise serializers.ValidationError("Username and password must be provided", code='authorization')
        
        attrs['user'] = user

        return attrs


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["id", "title", "content", "created_at"]
        read_only_fields = ["id", "user", 'created_at']
        extra_kwargs = {
            "title": {"required": True},
            "content": {"required": True}
        }

    def create(self, validated_data):
        note = Note.objects.create(**validated_data)

        note.save()

        return note
    

class UserNoteSerialization(serializers.ModelSerializer):
    notes = NoteSerializer(many=True, read_only=True)
    class Meta:
        model = User
        fields = ["id", "username", "email", "notes"]

