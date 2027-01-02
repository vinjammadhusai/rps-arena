import random

from .models import Match


def determine_result(player_choice, computer_choice):
    if player_choice == computer_choice:
        return Match.Result.DRAW

    winning_choices = {
        Match.Choice.ROCK: Match.Choice.SCISSORS,
        Match.Choice.PAPER: Match.Choice.ROCK,
        Match.Choice.SCISSORS: Match.Choice.PAPER,
    }
    if winning_choices[player_choice] == computer_choice:
        return Match.Result.WIN
    return Match.Result.LOSE


def play_game(player_id, player_choice):
    computer_choice = random.choice(Match.Choice.values)
    return Match.objects.create(
        player_id=player_id,
        player_choice=player_choice,
        computer_choice=computer_choice,
        result=determine_result(player_choice, computer_choice),
    )
