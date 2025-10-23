#!/bin/bash
# Start all AgriBrain services

echo "🚀 Starting AgriBrain System..."
echo "================================"

# Start Chat API (port 8000)
echo "📡 Starting Chat API on port 8000..."
cd backend
python api_server.py &
CHAT_PID=$!

# Start Calculator API (port 8001)
echo "🧮 Starting Calculator API on port 8001..."
python api_profit_calculator.py &
CALC_PID=$!

# Start Market Prices API (port 8002)
echo "🛒 Starting Market Prices API on port 8002..."
python api_market_prices.py &
MARKET_PID=$!

# Start Frontend (port 3000)
echo "🌐 Starting Frontend on port 3000..."
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "================================"
echo "✅ All services started!"
echo ""
echo "📡 Chat API:       http://127.0.0.1:8000"
echo "🧮 Calculator API: http://127.0.0.1:8001"
echo "🛒 Market API:     http://127.0.0.1:8002"
echo "🌐 Frontend:       http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop all services"
echo "================================"

# Wait for Ctrl+C
trap "kill $CHAT_PID $CALC_PID $MARKET_PID $FRONTEND_PID; exit" INT
wait
