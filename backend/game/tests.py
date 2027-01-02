import uuid
from unittest import TestCase
from unittest.mock import patch

from rest_framework import status
from rest_framework.test import APITestCase

from .models import Match
from .services import determine_result


class GameRulesTests(TestCase):
    def test_all_choice_combinations(self):
        expected = {
            ("rock", "rock"): "draw",
            ("rock", "paper"): "lose",
            ("rock", "scissors"): "win",
            ("paper", "rock"): "win",
            ("paper", "paper"): "draw",
            ("paper", "scissors"): "lose",
            ("scissors", "rock"): "lose",
            ("scissors", "paper"): "win",
            ("scissors", "scissors"): "draw",
        }
        for choices, result in expected.items():
            with self.subTest(player=choices[0], computer=choices[1]):
                self.assertEqual(determine_result(*choices), result)


class PlayGameApiTests(APITestCase):
    url = "/api/play/"

    @patch("game.services.random.choice", return_value=Match.Choice.SCISSORS)
    def test_valid_request_creates_and_returns_match(self, _computer_choice):
        player_id = uuid.uuid4()
        response = self.client.post(
            self.url,
            {"player_id": str(player_id), "player_choice": "rock"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["player_id"], str(player_id))
        self.assertEqual(response.data["computer_choice"], "scissors")
        self.assertEqual(response.data["result"], "win")
        self.assertEqual(Match.objects.count(), 1)

    def test_invalid_requests_return_400_without_creating_match(self):
        cases = [
            {"player_id": str(uuid.uuid4()), "player_choice": "lizard"},
            {"player_id": "not-a-uuid", "player_choice": "rock"},
            {"player_choice": "rock"},
            {"player_id": str(uuid.uuid4())},
        ]
        for payload in cases:
            with self.subTest(payload=payload):
                response = self.client.post(self.url, payload, format="json")
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Match.objects.count(), 0)

    def test_get_is_not_allowed(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_health_endpoint_still_works(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
