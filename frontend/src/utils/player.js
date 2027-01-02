const PLAYER_ID_KEY = "rps_arena_player_id";

function createPlayerId() {
    if (typeof crypto.randomUUID === "function") {
        return crypto.randomUUID();
    }

    return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, (character) => {
        const random = Math.floor(Math.random() * 16);
        const value = character === "x" ? random : (random & 0x3) | 0x8;
        return value.toString(16);
    });
}

export function getPlayerId() {
    let playerId = window.localStorage.getItem(PLAYER_ID_KEY);
    if (!playerId) {
        playerId = createPlayerId();
        window.localStorage.setItem(PLAYER_ID_KEY, playerId);
    }
    return playerId;
}
