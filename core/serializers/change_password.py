from rest_framework import serializers
from core.models import User


class ChangePasswordSerializer(serializers.ModelSerializer):

    c_password = serializers.CharField(write_only=True)
    old_password = serializers.CharField(write_only=True)

    class Meta:

        model = User
        fields = [ "password", "c_password", "old_password"]

    def validate(self, attrs):

        password = attrs.get("password")
        c_password = attrs.get("c_password")
        old_password = attrs.get("old_password")

        user = self.context.get("request").user

        if password != c_password:
            raise serializers.ValidationError("Passwords are not matching")
        
        if not user.check_password(old_password):
            raise serializers.ValidationError("incorrect old password")
        
        return attrs
    
    def update(self, instance, validated_data):
        
        instance.set_password(validated_data["password"])
        instance.save()

        return instance
    


    