// API configuration
// In production, set VITE_API_URL environment variable
// Example: VITE_API_URL=https://your-backend.railway.app

const rawUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
// Remove trailing slash if present to avoid double slashes
export const API_URL = rawUrl.replace(/\/+$/, '');

// Expose API_URL to window for debugging (only in development)
if (import.meta.env.DEV) {
  (window as any).__API_URL__ = API_URL;
}

