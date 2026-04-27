from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth import authenticate
from django.contrib.auth import get_user_model
from .serializers import UserSerializer

User = get_user_model()

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=False, methods=['post'])
    def signup(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({"message": "User created. Status is pending."}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def login(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        
        # We need to authenticate using email, but Django's default auth uses username.
        # We set USERNAME_FIELD='email' in models.py, so this should work.
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            if user.status != 'approved':
                return Response({"error": "Account is pending approval by an administrator."}, status=status.HTTP_403_FORBIDDEN)
            # Typically you'd return a JWT token here. For simplicity, just return user info.
            return Response({"message": "Login successful", "user": UserSerializer(user).data})
        return Response({"error": "Invalid Credentials"}, status=status.HTTP_401_UNAUTHORIZED)
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        # Only admin should do this. In a real app, add IsAdminUser permission.
        user = self.get_object()
        user.status = 'approved'
        user.save()
        return Response({"message": "User approved."})

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        user = self.get_object()
        user.delete()
        return Response({"message": "User rejected and deleted."})
