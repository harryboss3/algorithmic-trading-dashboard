@echo off
echo Starting Portfolio Monitor...

echo Starting Python Backend (FastAPI)...
start cmd /k "cd backend && uvicorn main:app --reload"

echo Starting React Frontend (Next.js)...
start cmd /k "cd frontend && npm run dev"

echo Both servers are starting up! 
echo You can close this small window, but leave the two new terminal windows open while using the app.
