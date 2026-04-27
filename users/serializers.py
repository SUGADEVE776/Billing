from rest_framework import serializers
from users.models import User, Customer, Product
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



class CustomerReadSerializer(serializers.ModelSerializer):

    class Meta:
        model = Customer
        fields = ['id', 'name', 'description', 'email', 'phone_number']

    
class CustomerWriteSerializer(serializers.ModelSerializer):

    class Meta:
        model = Customer
        fields = ['name', 'description', 'email', 'phone_number']



class ProductAddSerializer(serializers.ModelSerializer):

    name = serializers.CharField(max_length=255)
    description = serializers.CharField(allow_blank=True, required=False)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    count = serializers.IntegerField(min_value=0)

    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'count']

    
class ProductReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'product_id', 'count']