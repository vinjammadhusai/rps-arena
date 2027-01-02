from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializers import MatchSerializer, PlayGameSerializer
from .services import play_game


@api_view(['GET'])
def health_check(request):
    return Response(
        {
            "status": "success",
            "message": "RPS Arena backend is running"
        },
        status=status.HTTP_200_OK
    )


@api_view(["POST"])
def play_game_api(request):
    request_serializer = PlayGameSerializer(data=request.data)
    request_serializer.is_valid(raise_exception=True)
    match = play_game(**request_serializer.validated_data)
    return Response(MatchSerializer(match).data, status=status.HTTP_201_CREATED)
