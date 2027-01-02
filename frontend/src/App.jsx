import { useState, useEffect } from "react";
import api from "./services/api";

function App() {
    const [message, setMessage] = useState("");
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {
        api.get("health/")
            .then((response) => {
                setMessage(response.data.message);
            })
            .catch((error) => {
                console.error(error);
                setError("Unable to connect to backend");
            })
            .finally(() => {
                setLoading(false);
            });
    }, []);

    return (
        <div>
            <h1>RPS Arena</h1>

            {loading && <p>Connecting to backend...</p>}

            {message && <p>{message}</p>}

            {error && <p>{error}</p>}
        </div>
    );
}

export default App;