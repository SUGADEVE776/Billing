from rest_framework import serializers
from users.models import User
from rest_framework.validators import UniqueValidator



class UserSignupSerializer(serializers.Serializer):

    username = serializers.CharField(max_length=150, validators=[UniqueValidator(queryset=User.objects.all(), message="This username is already taken.")])
    email = serializers.EmailField(validators=[UniqueValidator(queryset=User.objects.all(), message="This email is already in use.")])
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True, min_length=8)


    def validate(self, data):

        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError("Passwords do not match.")
        return data


