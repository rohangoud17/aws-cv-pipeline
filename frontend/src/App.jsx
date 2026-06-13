import { useState, useEffect } from "react";
import Dashboard from "./components/Dashboard";

const API_URL = process.env.REACT_APP_API_URL || "YOUR_API_GATEWAY_URL";

export default function App() {
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Phase 3: Fetch results from API Gateway -> DynamoDB
    // fetch(`${API_URL}/results`)
    //   .then((res) => res.json())
    //   .then((data) => { setResults(data); setLoading(false); });

    // Placeholder until Phase 3
    setLoading(false);
  }, []);

  return (
    <div style={{ padding: "2rem", fontFamily: "sans-serif" }}>
      <h1>CV Pipeline Dashboard</h1>
      <p>Real-time object detection results from AWS Rekognition</p>
      {loading ? <p>Loading...</p> : <Dashboard results={results} />}
    </div>
  );
}