from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


# SIGNUP
@api_view(['POST'])
def signup(request):
    data = request.data

    if User.objects.filter(username=data.get('username')).exists():
        return Response({'error': 'User already exists'}, status=400)

    user = User.objects.create_user(
        username=data.get('username'),
        email=data.get('email'),
        password=data.get('password')
    )

    return Response({'message': 'User created successfully'})


# LOGIN
@api_view(['POST'])
def login(request):

    user = authenticate(
        username=request.data.get('username'),
        password=request.data.get('password')
    )

    if user:
        return Response({'message': 'Login success'})
    
    return Response({'error': 'Invalid credentials'}, status=400)