#!/usr/bin/env bash
source /Users/providencemtendereki/zim_ai_factory/venv/bin/activate
nohup python /Users/providencemtendereki/zim_ai_factory/backend/api_server.py > /Users/providencemtendereki/zim_ai_factory/backend.log 2>&1 &
cd /Users/providencemtendereki/zim_ai_factory/frontend
nohup npm run dev > /Users/providencemtendereki/zim_ai_factory/frontend.log 2>&1 &
echo "Backend → http://127.0.0.1:5001"
echo "Frontend → http://localhost:3000"
