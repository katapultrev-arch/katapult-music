
from django.contrib import admin
from .models import Profile, Post, MusicSubmission, StreamPlay, Playlist, Favorite

admin.site.register(Profile)
admin.site.register(Post)


@admin.register(MusicSubmission)
class MusicSubmissionAdmin(admin.ModelAdmin):
    list_display = ("title", "artist", "status", "plan", "created_at")
    list_filter = ("status", "plan")
    search_fields = ("title", "artist__username")
    actions = ["approve_music", "reject_music"]

    @admin.action(description="Approve selected music")
    def approve_music(self, request, queryset):
        queryset.update(status="Approved")
        self.message_user(request, "Selected music approved successfully.")

    @admin.action(description="Reject selected music")
    def reject_music(self, request, queryset):
        queryset.update(status="Rejected")
        self.message_user(request, "Selected music rejected.")


@admin.register(StreamPlay)
class StreamPlayAdmin(admin.ModelAdmin):
    list_display = ("song", "listener", "listened_seconds", "qualified", "started_at")
    list_filter = ("qualified",)


@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "created_at")


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ("user", "song", "created_at")
