from django.shortcuts import render
from rest_framework.views import APIView
from users.serializers import (
    UserSignupSerializer, 
    CustomerReadSerializer, 
    CustomerWriteSerializer,
    ProductAddSerializer, 
    ProductReadSerializer
)
from rest_framework.response import Response
from users.models import User, Customer, Product
from rest_framework import viewsets
from django.contrib.auth import authenticate
from users.utils import get_tokens_for_user
from rest_framework.permissions import AllowAny

class UserSignupView(APIView):

    def post(self, request):
        
        data = request.data
        serializer = UserSignupSerializer(data=data)
        if serializer.is_valid():
            data = serializer.validated_data
            User.objects.create_user(
                first_name=data['first_name'],
                last_name=data["last_name"],
                username=data['phone_number'],
                phone_number=data["phone_number"],
                password=data['password']
            )
            return Response({"message": "User created successfully."}, status=201)
        else:   
            return Response(serializer.errors, status=400)

    
class UserLoginView(APIView):

    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):

        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({"message": "Username and password are required."}, status=400)

        user = authenticate(request, username=username, password=password)

        if user is not None:
            tokens = get_tokens_for_user(user)
            return Response({"message": "Login successful.", "tokens": tokens}, status=200)
        else:
            return Response({"message": "Invalid credentials."}, status=401)



