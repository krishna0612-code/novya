from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.hashers import make_password
from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from .models import User
from .serializers import UserSerializer




User = get_user_model()

# SIGN UP CODE ********************************************************************

@api_view(['POST'])
def signup(request):
    data = request.data
    try:
        if User.objects.filter(username=data['username']).exists():
            return Response({'username': ['This username already exists.']}, status=status.HTTP_400_BAD_REQUEST)
        if User.objects.filter(email=data['email']).exists():
            return Response({'email': ['This email already exists.']}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create(
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            phone=data.get('phone',''),
            username=data['username'],
            email=data['email'],
            role=data['role'],
            parent_email=data['parent_email'],
            password=make_password(data['password']),
        )
        user.save()
        return Response({'message': 'User created successfully'}, status=status.HTTP_201_CREATED)
    except Exception as e:
        print("Signup error:", e)
        return Response({'error': 'Something went wrong'}, status=status.HTTP_400_BAD_REQUEST)
    
#LOGIN CODE *****************************************************************************

class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)
        if user:
            serializer = UserSerializer(user)
            return Response({'success': True, 'user': serializer.data}, status=status.HTTP_200_OK)
        else:
            return Response({'success': False, 'error': 'Invalid username or password'}, status=status.HTTP_400_BAD_REQUEST)





