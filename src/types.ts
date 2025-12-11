export interface ScoreBreakdown {
    structure: number;
    skillMatch: number;
    experience: number;
    language: number;
    ats: number;
  }
  
  export interface ResumeResult {
    id: string;
    fileName: string;
    score: number; // 0–100
    breakdown: ScoreBreakdown;
    strengths: string[];
    suggestions: string[];
  }
  

