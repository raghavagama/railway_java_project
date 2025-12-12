import React, { useState } from "react";
import { ResumeResult } from "./types";
import { ResumeUpload } from "./components/ResumeUpload";
import { ResultsTable } from "./components/ResultsTable";

const App: React.FC = () => {
  const [results, setResults] = useState<ResumeResult[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleResults = (data: ResumeResult[]) => {
    setResults(data);
  };

  const handleLoading = (value: boolean) => {
    setIsLoading(value);
  };

  const handleError = (msg: string | null) => {
    setError(msg);
  };

  console.log("App component rendering");

  return (
    <div style={{ minHeight: "100vh", backgroundColor: "#f1f5f9", color: "#0f172a" }}>
      <header style={{ backgroundColor: "#4f46e5", color: "white", padding: "1rem", boxShadow: "0 1px 3px rgba(0,0,0,0.1)" }}>
        <div style={{ maxWidth: "1024px", margin: "0 auto", padding: "0 1rem", display: "flex", alignItems: "center", justifyContent: "space-between" }}>
          <h1 style={{ fontSize: "1.5rem", fontWeight: "600", margin: 0 }}>
            Resume Score Analyzer
          </h1>
          <span style={{ fontSize: "0.875rem", opacity: 0.8 }}>
            Upload resumes → Get score out of 100 + suggestions
          </span>
        </div>
      </header>

      <main style={{ maxWidth: "1024px", margin: "0 auto", padding: "1.5rem" }}>
        <section style={{ backgroundColor: "white", borderRadius: "0.5rem", boxShadow: "0 1px 3px rgba(0,0,0,0.1)", padding: "1.5rem", marginBottom: "1.5rem" }}>
          <ResumeUpload
            onResults={handleResults}
            onLoading={handleLoading}
            onError={handleError}
          />

          {isLoading && (
            <p style={{ marginTop: "0.75rem", fontSize: "0.875rem", color: "#4f46e5" }}>
              Analyzing resumes… please wait.
            </p>
          )}

          {error && (
            <p style={{ marginTop: "0.75rem", fontSize: "0.875rem", color: "#dc2626" }}>
              {error}
            </p>
          )}
        </section>

        <section style={{ backgroundColor: "white", borderRadius: "0.5rem", boxShadow: "0 1px 3px rgba(0,0,0,0.1)", padding: "1.5rem" }}>
          <h2 style={{ fontSize: "1.125rem", fontWeight: "600", marginBottom: "0.75rem" }}>Results</h2>
          {results.length === 0 ? (
            <p style={{ fontSize: "0.875rem", color: "#64748b" }}>
              No results yet. Upload some resumes to see scores and suggestions.
            </p>
          ) : (
            <ResultsTable results={results} />
          )}
        </section>
      </main>
    </div>
  );
};

export default App;

