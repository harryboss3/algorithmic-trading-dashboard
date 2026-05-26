# Local LLM Port Monitor

A full-stack algorithmic trading dashboard and portfolio backtester designed to evaluate Risk-Parity, Momentum, and Dual Momentum (Canary) strategies using Riskfolio-Lib.

## Tech Stack
- **Frontend:** Next.js (React, Tailwind CSS, Recharts)
- **Backend:** Python (FastAPI, Pandas, YFinance, Riskfolio-Lib)

---

## 🚀 Quick Start Guide

To run this project locally, you need to start both the Python backend and the Next.js frontend. 

### 1. Start the Python Backend
The backend serves the API and runs the heavy mathematical optimization algorithms (Riskfolio).

1. Open a terminal and navigate to the `backend` folder:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment (optional but recommended):
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
   *(The backend should now be running at `http://localhost:8000`)*

### 2. Start the Next.js Frontend
The frontend is the interactive web dashboard.

1. Open a **second** terminal window and navigate to the `frontend` folder:
   ```bash
   cd frontend
   ```
2. Install the Node.js dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
4. Open your browser and go to `http://localhost:3000`

---

## Features included
- **Riskfolio Max Sortino Optimization**
- **Trend Following (200-Day SMA Filter)**
- **Relative Momentum (Top 10 Fastest Moving Assets)**
- **Dual Momentum Canary Protocol (Gold/GLD Fallback)**
- **Pure DCA Benchmark**
