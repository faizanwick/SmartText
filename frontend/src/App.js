import React, { useState } from "react";
import axios from "axios";

function App() {
  const [singleText, setSingleText] = useState("");
  const [summary, setSummary] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSummarizeRaw = async () => {
    if (!singleText.trim()) return;

    try {
      setLoading(true);
      const response = await axios.post(
        "http://127.0.0.1:8000/summarize/raw/",
        singleText, // send raw text directly
        {
          headers: { "Content-Type": "text/plain" }, // important!
          params: {
            max_length: 200,
            min_length: 50
          }
        }
      );
      setSummary(response.data.summary);
    } catch (error) {
      console.error(error);
      alert("Error summarizing text.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: "800px", margin: "50px auto", fontFamily: "Arial" }}>
      <h1>SmartText Summarizer</h1>
      <textarea
        rows={15}
        style={{ width: "100%", padding: "10px", fontSize: "16px" }}
        placeholder="Paste your text here (multi-line supported)..."
        value={singleText}
        onChange={(e) => setSingleText(e.target.value)}
      />
      <button
        onClick={handleSummarizeRaw}
        style={{ marginTop: "10px", padding: "10px 20px", fontSize: "16px" }}
        disabled={loading}
      >
        {loading ? "Summarizing..." : "Summarize"}
      </button>

      {summary && (
        <div style={{ marginTop: "20px", padding: "15px", background: "#f0f0f0" }}>
          <h3>Summary:</h3>
          <p>{summary}</p>
        </div>
      )}
    </div>
  );
}

export default App;
