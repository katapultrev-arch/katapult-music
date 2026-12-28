from django.contrib import admin
from .models import Profile, Post, MusicSubmission

admin.site.register(Profile)
admin.site.register(Post)

@admin.register(MusicSubmission)
class MusicSubmissionAdmin(admin.ModelAdmin):
    list_display = ("title", "artist", "status", "plan", "created_at")
    list_filter = ("status", "plan")
    search_fields = ("title", "artist__username")