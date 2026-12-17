from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet, ViewSet
from rest_framework.decorators import action
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated,AllowAny,IsAuthenticatedOrReadOnly,IsAdminUser
from .serializers import BookSerializer,UserRegisterSerializer,LoginSerializer
from .models import Book

# Create your views here.
def generate_token(user):
    refresh = RefreshToken.for_user(user)
    print(str(refresh))
    print(str(refresh.access_token))
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token)
    }

class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    

class UserViewSet(ViewSet):
    @action(methods=['post'], detail=False)
    def register(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'message': 'User registered successfully'},
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
@action(methods=['post'], detail=False)
def login(self, request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        print(serializer.validated_data)
        tokens = generate_token(serializer.validated_data['user'])
        return Response({
            'message': 'success',
            'refresh': tokens['refresh'],
            'access': tokens['access']
        })
    return Response({
        'error': serializer.errors},
        status=status.HTTP_401_UNAUTHORIZED
    )

@action(methods=['get'], detail=False, permission_classes=[IsAuthenticated])
def me(self, request):
    user = request.user
    return Response({
        'message': 'Hello',
        'email': user.email,
        'username': user.username})

@action(methods=['post'], detail=False, permission_classes=[IsAuthenticated])
def logout(self, request):
    refresh = request.data['refresh']
    token = RefreshToken(refresh)
    token.blacklist()
    return Response({'message': 'Logged out successfully'})

class PermissionDemoViewSet(ViewSet):
    @action(methods=['get'], detail=False, permission_classes=[AllowAny])
    def open_route(self, request):
        return Response({'message': 'Accessible to all.'})

    @action(methods=['get'], detail=False, permission_classes=[IsAuthenticated])
    def only_logged_in(self, request):
        return Response({'message': 'This is an endpoint which is accessible only to logged in user.'})

    @action(methods=['get', 'post'], detail=False, permission_classes=[IsAuthenticatedOrReadOnly])
    def read_or_write(self, request):
        if request.method == 'GET':
            return Response({'message': 'Accessible to all.'})
        return Response({'message': 'This is an endpoint which is accessible only to logged in user.'})

    @action(methods=['get'], detail=False, permission_classes=[IsAdminUser])
    def only_admin(self, request):
        return Response({'message': 'This is an endpoint which is accessible only to admin in user.'})

