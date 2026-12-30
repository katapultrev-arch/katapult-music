from django.db import models
from django.contrib.auth.models import User
from cloudinary_storage.storage import VideoMediaCloudinaryStorage

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)

    def __str__(self):
        return self.user.username

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    title = models.CharField(max_length=200, blank=True)
    content = models.TextField(blank=True)
    image = models.ImageField(upload_to="posts/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or f"Post {self.id}"

class MusicSubmission(models.Model):
    artist = models.ForeignKey(User, on_delete=models.CASCADE, related_name="submissions",
null=True,blank= True)
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=100, blank=True, default="")
    audio = models.FileField(upload_to="submissions/audio/", storage=VideoMediaCloudinaryStorage())
    cover = models.ImageField(upload_to="submissions/covers/", blank=True, null=True)
    status = models.CharField(max_length=20, default="Pending")
    plan = models.CharField(max_length=10, choices=[("FREE","FREE"),("PRO","PRO")], default="FREE")
    created_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    isrc = models.CharField(max_length=12, unique=True, null=True, blank=True)
    upc = models.CharField(max_length=13, unique=True, null=True, blank=True)

    def __str__(self):
        return f"{self.title} - {self.artist}"