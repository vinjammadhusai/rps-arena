from django.contrib import admin
from .models import Match


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ("id", "player_id", "player_choice", "computer_choice", "result", "created_at")
    list_filter = ("result", "player_choice", "computer_choice", "created_at")
    readonly_fields = ("player_id", "player_choice", "computer_choice", "result", "created_at")
    ordering = ("-created_at", "-id")

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_view_permission(self, request, obj=None):
        return request.user.has_perm("game.view_match") or request.user.has_perm("game.change_match")
