from django.db import models


class MatchChoice(models.TextChoices):
    ROCK = "rock", "Rock"
    PAPER = "paper", "Paper"
    SCISSORS = "scissors", "Scissors"


class MatchResult(models.TextChoices):
    WIN = "win", "Win"
    LOSE = "lose", "Lose"
    DRAW = "draw", "Draw"


class Match(models.Model):
    # Keep these aliases so serializers, services, and callers retain the
    # existing Match.Choice and Match.Result interfaces.
    Choice = MatchChoice
    Result = MatchResult

    player_id = models.UUIDField(db_index=True)
    player_choice = models.CharField(max_length=10, choices=MatchChoice.choices)
    computer_choice = models.CharField(max_length=10, choices=MatchChoice.choices)
    result = models.CharField(max_length=10, choices=MatchResult.choices)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(player_choice__in=MatchChoice.values),
                name="match_valid_player_choice",
            ),
            models.CheckConstraint(
                condition=models.Q(computer_choice__in=MatchChoice.values),
                name="match_valid_computer_choice",
            ),
            models.CheckConstraint(
                condition=models.Q(result__in=MatchResult.values),
                name="match_valid_result",
            ),
        ]

    def __str__(self):
        return f"{self.player_choice} vs {self.computer_choice}: {self.result}"
