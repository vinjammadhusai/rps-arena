import api from "./api";

export async function playGame(playerId, playerChoice) {
    const response = await api.post("play/", {
        player_id: playerId,
        player_choice: playerChoice,
    });
    return response.data;
}
