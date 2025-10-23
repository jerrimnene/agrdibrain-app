#!/bin/bash
# 🚀 AgriBrain VPS One-Click Deployment Script
# This will set up everything on Ubuntu 22.04

set -e  # Exit on error

echo "🌾 AgriBrain VPS Deployment Starting..."
echo "================================================"

# Update system
echo "📦 Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install dependencies
echo "📦 Installing dependencies..."
sudo apt install -y python3.11 python3-pip python3-venv nodejs npm nginx certbot python3-certbot-nginx git curl

# Install Ollama
echo "🤖 Installing Ollama..."
if ! command -v ollama &> /dev/null; then
    curl -fsSL https://ollama.ai/install.sh | sh
    echo "✅ Ollama installed"
else
    echo "✅ Ollama already installed"
fi

# Start Ollama service
echo "🚀 Starting Ollama..."
sudo systemctl enable ollama 2>/dev/null || true
sudo systemctl start ollama 2>/dev/null || ollama serve > /dev/null 2>&1 &

# Pull Mistral model
echo "📥 Pulling Mistral model (this may take a few minutes)..."
ollama pull mistral

# Get current directory
APP_DIR=$(pwd)
echo "📁 Working in: $APP_DIR"

# Setup Backend
echo "🐍 Setting up Python backend..."
cd "$APP_DIR/backend"

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install --upgrade pip
pip install -r requirements.txt

echo "✅ Backend setup complete"

# Setup Frontend
echo "⚛️ Setting up Next.js frontend..."
cd "$APP_DIR/frontend"

# Install Node dependencies
npm install

# Build production frontend
npm run build

echo "✅ Frontend setup complete"

# Create systemd service for backend
echo "⚙️ Creating systemd services..."

sudo tee /etc/systemd/system/agribrain-backend.service > /dev/null <<EOF
[Unit]
Description=AgriBrain Backend API
After=network.target ollama.service

[Service]
Type=simple
User=$USER
WorkingDirectory=$APP_DIR/backend
Environment="PATH=$APP_DIR/backend/venv/bin:/usr/bin"
ExecStart=$APP_DIR/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Create systemd service for frontend
sudo tee /etc/systemd/system/agribrain-frontend.service > /dev/null <<EOF
[Unit]
Description=AgriBrain Frontend
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$APP_DIR/frontend
Environment="NODE_ENV=production"
Environment="NEXT_PUBLIC_API_URL=http://localhost:8000"
ExecStart=/usr/bin/npm start
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Reload systemd and start services
echo "🚀 Starting services..."
sudo systemctl daemon-reload
sudo systemctl enable agribrain-backend agribrain-frontend
sudo systemctl start agribrain-backend
sudo systemctl start agribrain-frontend

# Wait a moment for services to start
sleep 5

# Check service status
echo "📊 Service Status:"
sudo systemctl status agribrain-backend --no-pager | head -10
sudo systemctl status agribrain-frontend --no-pager | head -10

# Configure Nginx
echo "🌐 Configuring Nginx..."

sudo tee /etc/nginx/sites-available/agribrain > /dev/null <<'EOF'
server {
    listen 80;
    server_name _;

    # Frontend
    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Backend direct access
    location /query {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /markets {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /market {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
EOF

# Enable site
sudo ln -sf /etc/nginx/sites-available/agribrain /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default

# Test and restart Nginx
sudo nginx -t
sudo systemctl restart nginx

# Configure firewall
echo "🔒 Configuring firewall..."
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 80/tcp    # HTTP
sudo ufw allow 443/tcp   # HTTPS
sudo ufw --force enable

# Get server IP
SERVER_IP=$(curl -s ifconfig.me)

echo ""
echo "================================================"
echo "✅ 🎉 DEPLOYMENT COMPLETE! 🎉"
echo "================================================"
echo ""
echo "🌍 Your AgriBrain is now live at:"
echo "   http://$SERVER_IP"
echo ""
echo "📊 Check services status:"
echo "   sudo systemctl status agribrain-backend"
echo "   sudo systemctl status agribrain-frontend"
echo ""
echo "📝 View logs:"
echo "   sudo journalctl -u agribrain-backend -f"
echo "   sudo journalctl -u agribrain-frontend -f"
echo ""
echo "🔄 Restart services:"
echo "   sudo systemctl restart agribrain-backend"
echo "   sudo systemctl restart agribrain-frontend"
echo ""
echo "🔒 To add SSL (HTTPS) with your domain:"
echo "   sudo certbot --nginx -d yourdomain.com"
echo ""
echo "================================================"
