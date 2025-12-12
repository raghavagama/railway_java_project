import React from "react";
import { ResumeResult } from "../types";

interface ResultsTableProps {
  results: ResumeResult[];
}

export const ResultsTable: React.FC<ResultsTableProps> = ({ results }) => {
  const tableStyle: React.CSSProperties = {
    width: "100%",
    fontSize: "0.875rem",
    border: "1px solid #e2e8f0",
    borderCollapse: "collapse"
  };

  const thStyle: React.CSSProperties = {
    padding: "0.5rem 0.75rem",
    borderBottom: "1px solid #e2e8f0",
    textAlign: "left",
    backgroundColor: "#f1f5f9",
    fontWeight: "500"
  };

  const tdStyle: React.CSSProperties = {
    padding: "0.5rem 0.75rem",
    borderBottom: "1px solid #e2e8f0",
    verticalAlign: "top"
  };

  return (
    <div style={{ overflowX: "auto" }}>
      <table style={tableStyle}>
        <thead>
          <tr>
            <th style={thStyle}>#</th>
            <th style={thStyle}>File Name</th>
            <th style={thStyle}>Score / 100</th>
            <th style={thStyle}>Strengths</th>
            <th style={thStyle}>Top Suggestions</th>
          </tr>
        </thead>
        <tbody>
          {results.map((item, index) => (
            <tr key={item.id} style={{ backgroundColor: index % 2 === 0 ? "white" : "#f8fafc" }}>
              <td style={tdStyle}>{index + 1}</td>
              <td style={tdStyle}>{item.fileName}</td>
              <td style={{ ...tdStyle, fontWeight: "600" }}>{item.score}</td>
              <td style={tdStyle}>
                <ul style={{ listStyle: "disc inside", margin: 0, padding: 0 }}>
                  {item.strengths.map((s, i) => (
                    <li key={i} style={{ marginBottom: "0.25rem" }}>{s}</li>
                  ))}
                </ul>
              </td>
              <td style={tdStyle}>
                <ul style={{ listStyle: "disc inside", margin: 0, padding: 0, color: "#b91c1c" }}>
                  {item.suggestions.slice(0, 3).map((s, i) => (
                    <li key={i} style={{ marginBottom: "0.25rem" }}>{s}</li>
                  ))}
                </ul>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

