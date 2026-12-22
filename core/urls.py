from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProfileViewSet, PostViewSet, health, register, login_view, MusicSubmissionViewSet

router = DefaultRouter()
router.register('profiles', ProfileViewSet)
router.register('posts', PostViewSet)
router.register('music', MusicSubmissionViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('health/', health),
    path('register/', register),
    path('login/', login_view),
]