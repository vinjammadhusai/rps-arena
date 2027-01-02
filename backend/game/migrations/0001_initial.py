from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Match",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("player_id", models.UUIDField(db_index=True)),
                ("player_choice", models.CharField(choices=[("rock", "Rock"), ("paper", "Paper"), ("scissors", "Scissors")], max_length=10)),
                ("computer_choice", models.CharField(choices=[("rock", "Rock"), ("paper", "Paper"), ("scissors", "Scissors")], max_length=10)),
                ("result", models.CharField(choices=[("win", "Win"), ("lose", "Lose"), ("draw", "Draw")], max_length=10)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at", "-id"]},
        ),
        migrations.AddConstraint(
            model_name="match",
            constraint=models.CheckConstraint(condition=models.Q(("player_choice__in", ["rock", "paper", "scissors"])), name="match_valid_player_choice"),
        ),
        migrations.AddConstraint(
            model_name="match",
            constraint=models.CheckConstraint(condition=models.Q(("computer_choice__in", ["rock", "paper", "scissors"])), name="match_valid_computer_choice"),
        ),
        migrations.AddConstraint(
            model_name="match",
            constraint=models.CheckConstraint(condition=models.Q(("result__in", ["win", "lose", "draw"])), name="match_valid_result"),
        ),
    ]
