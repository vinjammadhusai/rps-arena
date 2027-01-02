from rest_framework import serializers

from .models import Match


class PlayGameSerializer(serializers.Serializer):
    player_id = serializers.UUIDField()
    player_choice = serializers.ChoiceField(choices=Match.Choice.choices)


class MatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Match
        fields = [
            "id",
            "player_id",
            "player_choice",
            "computer_choice",
            "result",
            "created_at",
        ]
        read_only_fields = fields
