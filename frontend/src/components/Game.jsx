import { useState } from "react";
import { playGame } from "../services/gameService";
import { getPlayerId } from "../utils/player";

const choices = [
    { value: "rock", label: "Rock", emoji: "\u270A" },
    { value: "paper", label: "Paper", emoji: "\u270B" },
    { value: "scissors", label: "Scissors", emoji: "\u270C\uFE0F" },
];

const resultStyles = {
    win: "text-emerald-300",
    lose: "text-rose-300",
    draw: "text-amber-300",
};

const resultMessages = {
    win: "You Win!",
    lose: "You Lose!",
    draw: "It's a Draw!",
};

function choiceDetails(value) {
    return choices.find((choice) => choice.value === value);
}

export default function Game() {
    const [match, setMatch] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    async function handlePlay(choice) {
        if (loading) return;

        setLoading(true);
        setError("");
        setMatch(null);
        try {
            const playerId = getPlayerId();
            setMatch(await playGame(playerId, choice));
        } catch {
            setError("We couldn't reach the game server. Please try again.");
        } finally {
            setLoading(false);
        }
    }

    function resetGame() {
        setMatch(null);
        setError("");
    }

    return (
        <main className="flex min-h-screen items-center justify-center bg-slate-950 px-4 py-10 text-slate-100">
            <section className="w-full max-w-xl rounded-3xl border border-slate-700 bg-slate-900 p-6 shadow-2xl shadow-black/30 sm:p-10">
                <header className="mb-9 text-center">
                    <p className="mb-3 text-sm font-semibold uppercase tracking-[0.3em] text-cyan-300">RPS ARENA</p>
                    <h1 className="text-3xl font-bold tracking-tight sm:text-4xl">Challenge the computer</h1>
                    <p className="mt-3 text-slate-400">Choose your move to play a round.</p>
                </header>

                <div className="grid grid-cols-1 gap-3 sm:grid-cols-3">
                    {choices.map((choice) => (
                        <button
                            key={choice.value}
                            type="button"
                            aria-label={`Play ${choice.label}`}
                            disabled={loading}
                            onClick={() => handlePlay(choice.value)}
                            className="rounded-2xl border border-slate-700 bg-slate-800 px-4 py-5 text-left transition hover:-translate-y-1 hover:border-cyan-400 hover:bg-slate-700 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-cyan-300 disabled:cursor-not-allowed disabled:opacity-50 sm:text-center"
                        >
                            <span aria-hidden="true" className="mr-3 text-3xl sm:mr-0 sm:block">{choice.emoji}</span>
                            <span className="font-semibold">{choice.label}</span>
                        </button>
                    ))}
                </div>

                {loading && <p role="status" className="mt-6 text-center text-cyan-200">Computer is choosing...</p>}
                {error && <p role="alert" className="mt-6 rounded-xl bg-rose-950/60 p-4 text-center text-rose-200">{error}</p>}

                {match && (
                    <div aria-live="polite" className="mt-8 rounded-2xl border border-slate-700 bg-slate-950/70 p-5 text-center">
                        <p className={`text-2xl font-bold ${resultStyles[match.result]}`}>
                            {resultMessages[match.result]}
                        </p>
                        <div className="mt-5 grid grid-cols-2 gap-3 text-sm">
                            {[ ["You", match.player_choice], ["Computer", match.computer_choice] ].map(([name, value]) => {
                                const choice = choiceDetails(value);
                                return (
                                    <div key={name} className="rounded-xl bg-slate-900 p-4">
                                        <p className="text-slate-400">{name}</p>
                                        <p className="mt-2 text-lg font-semibold capitalize text-white">
                                            <span aria-hidden="true" className="mr-2">{choice?.emoji}</span>{value}
                                        </p>
                                    </div>
                                );
                            })}
                        </div>
                        <button
                            type="button"
                            onClick={resetGame}
                            className="mt-6 rounded-xl bg-cyan-400 px-5 py-3 font-bold text-slate-950 transition hover:bg-cyan-300 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-cyan-200"
                        >
                            Play Again
                        </button>
                    </div>
                )}
            </section>
        </main>
    );
}
