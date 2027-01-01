from rest_framework import permissions
from rest_framework.parsers import MultiPartParser, FormParser
from .models import MusicSubmission
from .serializers import MusicSubmissionSerializer
from rest_framework import viewsets
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from .models import Profile, Post
from .serializers import ProfileSerializer, PostSerializer
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.permissions import AllowAny

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer

@api_view(['GET'])
def health(request):
    return Response({'status': 'ok', 'app': 'katapult-backend'})

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    username = request.data.get('username')
    email = request.data.get('email')
    password = request.data.get('password')
    if not username or not password:
        return Response({'error': 'username and password required'}, status=400)
    if User.objects.filter(username=username).exists():
        return Response({'error': 'username taken'}, status=400)
    user = User.objects.create_user(username=username, email=email, password=password)
    return Response({'message': 'account created', 'username': user.username})

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)
    if user is None:
        return Response({'error': 'wrong username or password'}, status=400)
    return Response({'message': 'login ok', 'username': user.username})

class MusicSubmissionViewSet(viewsets.ModelViewSet):
    queryset = MusicSubmission.objects.filter(status="Approved").order_by("-created_at")
    serializer_class = MusicSubmissionSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    parser_classes = [MultiPartParser, FormParser]

    def perform_create(self, serializer):serializer.save(artist=self.request.user)