from rest_framework import serializers
from .models import Profile, Post, MusicSubmission

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = "__all__"

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = "__all__"

class MusicSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MusicSubmission
        fields = "__all__"
        read_only_fields = ["artist", "created_at", "status"]