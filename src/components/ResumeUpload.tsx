import React, { useState } from "react";
import axios from "axios";
import { ResumeResult } from "../types";
import { API_URL } from "../config";

interface ResumeUploadProps {
  onResults: (results: ResumeResult[]) => void;
  onLoading: (loading: boolean) => void;
  onError: (msg: string | null) => void;
}

export const ResumeUpload: React.FC<ResumeUploadProps> = ({
  onResults,
  onLoading,
  onError,
}) => {
  const [files, setFiles] = useState<FileList | null>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      setFiles(e.target.files);
      console.log("Files selected:", Array.from(e.target.files).map(f => ({
        name: f.name,
        size: f.size,
        type: f.type
      })));
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!files || files.length === 0) {
      onError("Please select at least one resume file.");
      return;
    }

    onError(null);
    onLoading(true);

    try {
      const formData = new FormData();
      // Append all selected files
      Array.from(files).forEach((file) => {
        formData.append("files", file);
      });

      console.log("Uploading to:", `${API_URL}/analyze-bulk`);
      console.log("Files being uploaded:", Array.from(files).map(f => f.name));
      console.log("FormData entries:", Array.from(formData.entries()));

      const response = await axios.post<ResumeResult[]>(
        `${API_URL}/analyze-bulk`,
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      console.log("✅ API Response received:");
      console.log("Status:", response.status);
      console.log("Headers:", response.headers);
      console.log("Data:", response.data);
      console.log("Number of results:", response.data.length);
      
      // Log each result in detail
      response.data.forEach((result, index) => {
        console.log(`\nResult ${index + 1}:`);
        console.log("  ID:", result.id);
        console.log("  File:", result.fileName);
        console.log("  Score:", result.score);
        console.log("  Breakdown:", result.breakdown);
        console.log("  Strengths:", result.strengths);
        console.log("  Suggestions:", result.suggestions);
      });

      onResults(response.data);
    } catch (err: any) {
      console.error("❌ Error occurred:");
      console.error("Error object:", err);
      console.error("Error message:", err?.message);
      console.error("Error response:", err?.response);
      console.error("Error response data:", err?.response?.data);
      console.error("Error response status:", err?.response?.status);
      console.error("Error response headers:", err?.response?.headers);
      
      onError(
        err?.response?.data?.message ||
        err?.response?.data?.detail ||
        err?.message ||
          "Something went wrong while analyzing resumes."
      );
    } finally {
      onLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ display: "flex", flexDirection: "column", gap: "0.75rem" }}>
      <div>
        <label style={{ display: "block", fontSize: "0.875rem", fontWeight: "500", marginBottom: "0.25rem" }}>
          Upload resumes (PDF / DOCX / TXT)
        </label>
        <input
          type="file"
          multiple
          accept=".pdf,.doc,.docx,.txt"
          onChange={handleFileChange}
          style={{ display: "block", width: "100%", fontSize: "0.875rem", border: "1px solid #cbd5e1", borderRadius: "0.25rem", padding: "0.5rem" }}
        />
        <p style={{ marginTop: "0.25rem", fontSize: "0.75rem", color: "#64748b" }}>
          You can select multiple files at once.
        </p>
      </div>

      <button
        type="submit"
        style={{
          display: "inline-flex",
          alignItems: "center",
          padding: "0.5rem 1rem",
          backgroundColor: "#4f46e5",
          color: "white",
          fontSize: "0.875rem",
          fontWeight: "500",
          borderRadius: "0.25rem",
          border: "none",
          cursor: files && files.length > 0 ? "pointer" : "not-allowed",
          opacity: files && files.length > 0 ? 1 : 0.6
        }}
        disabled={!files || files.length === 0}
        onMouseOver={(e) => {
          if (files && files.length > 0) {
            e.currentTarget.style.backgroundColor = "#4338ca";
          }
        }}
        onMouseOut={(e) => {
          if (files && files.length > 0) {
            e.currentTarget.style.backgroundColor = "#4f46e5";
          }
        }}
      >
        Analyze Resumes
      </button>
    </form>
  );
};
