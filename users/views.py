from django.shortcuts import render
from rest_framework.views import APIView
from users.serializers import UserSignupSerializer


class UserSignupView(APIView):
    def post(self, request, *args, **kwargs):
        
        data = request.data
        serializer = UserSignupSerializer(data=data)
        if serializer.is_valid():
            User.objects.create_user(
                username=serializer.validated_data['username'],
                email=serializer.validated_data['email'],
                password=serializer.validated_data['password']
            )
            return Response({"message": "User created successfully."}, status=201)
        else:   
            return Response(serializer.errors, status=400)