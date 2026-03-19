from rest_framework import serializers
from core.models import User
from core.utils.exceptions import ConflictException

class UserCreateSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:

        model = User
        fields = [ 
            "id", 
            "email", 
            "first_name", 
            "last_name", 
            "gender", 
            "dob", 
            "password"
        ]

        extra_kwargs = {
            "email": {"validators": []}  # 👈 THIS LINE
        }

    def validate_email(self, value):

        if User.objects.filter(email=value).exists():
            raise ConflictException("Email already exist")
        
        return value
    

    def create(self, validated_data):

        user = User.objects.create_user(**validated_data)
        return user
