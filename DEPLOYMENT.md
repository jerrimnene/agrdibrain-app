# 🚀 Deployment Guide - AgriBrain

This guide covers multiple deployment options for AgriBrain, from simple to production-ready.

## 📋 Deployment Options

### Option 1: GitHub Pages (Frontend Only - Static Demo)
✅ Free  
✅ Easy  
❌ No backend functionality  

### Option 2: Vercel (Frontend) + Render/Railway (Backend)
✅ Free tier available  
✅ Good for production  
✅ Auto-deployments from Git  

### Option 3: Full VPS (DigitalOcean, Linode, AWS)
✅ Full control  
✅ Production-ready  
💰 Costs $5-20/month  

### Option 4: Docker + Cloud Run / Fly.io
✅ Modern & scalable  
✅ Easy to manage  
💰 Free tier available  

---

## 🎯 Recommended: Vercel + Render (Free Tier)

This is the easiest production deployment with free tiers for both services.

### Step 1: Push to GitHub

```bash
# Create a new repository on GitHub (github.com/new)
# Then link your local repo to GitHub:

git remote add origin https://github.com/YOUR_USERNAME/agribrain.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy Frontend to Vercel

1. **Go to [vercel.com](https://vercel.com)** and sign up
2. Click **"Add New Project"**
3. **Import** your GitHub repository
4. Configure:
   - **Framework Preset**: Next.js
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `.next`
5. Add **Environment Variable**:
   - Name: `NEXT_PUBLIC_API_URL`
   - Value: `https://your-backend-url.onrender.com` (we'll get this next)
6. Click **Deploy**

Your frontend will be live at: `https://your-project.vercel.app`

### Step 3: Deploy Backend to Render

1. **Go to [render.com](https://render.com)** and sign up
2. Click **"New +"** → **"Web Service"**
3. **Connect** your GitHub repository
4. Configure:
   - **Name**: `agribrain-backend`
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. **Environment Variables**:
   - `PYTHON_VERSION`: `3.11.0`
   - `OLLAMA_HOST`: (if using external Ollama service)
6. Click **Create Web Service**

Your backend will be live at: `https://agribrain-backend.onrender.com`

### Step 4: Update Frontend Environment Variable

Go back to Vercel → Your Project → Settings → Environment Variables

Update `NEXT_PUBLIC_API_URL` to your Render backend URL:
```
https://agribrain-backend.onrender.com
```

Redeploy your frontend.

### ⚠️ Important for Render Free Tier

- Free tier spins down after 15 minutes of inactivity
- First request after sleep takes 30-60 seconds
- Consider upgrading to $7/month for always-on service

---

## 🐳 Option 2: Docker Deployment

### Create Dockerfiles

**Backend Dockerfile** (`backend/Dockerfile`):

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Frontend Dockerfile** (`frontend/Dockerfile`):

```dockerfile
FROM node:18-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM node:18-alpine

WORKDIR /app

COPY --from=builder /app/.next ./.next
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./package.json
COPY --from=builder /app/public ./public

EXPOSE 3000

CMD ["npm", "start"]
```

**Docker Compose** (`docker-compose.yml`):

```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - OLLAMA_HOST=http://host.docker.internal:11434
    volumes:
      - ./backend/data:/app/data

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://localhost:8000
    depends_on:
      - backend
```

**Deploy with Docker:**

```bash
docker-compose up --build
```

### Deploy to Fly.io (with Docker)

```bash
# Install Fly CLI
curl -L https://fly.io/install.sh | sh

# Login
fly auth login

# Deploy backend
cd backend
fly launch --name agribrain-backend
fly deploy

# Deploy frontend
cd ../frontend
fly launch --name agribrain-frontend
fly deploy
```

---

## 🖥️ Option 3: VPS Deployment (Ubuntu 22.04)

### Step 1: Get a VPS

- **DigitalOcean**: $6/month droplet
- **Linode**: $5/month
- **Hetzner**: €4.51/month
- **AWS Lightsail**: $5/month

### Step 2: Initial Server Setup

```bash
# SSH into your server
ssh root@YOUR_SERVER_IP

# Update system
apt update && apt upgrade -y

# Install dependencies
apt install -y python3.11 python3-pip nodejs npm nginx certbot python3-certbot-nginx git

# Create app user
adduser agribrain
usermod -aG sudo agribrain
su - agribrain
```

### Step 3: Clone and Setup

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/agribrain.git
cd agribrain

# Backend setup
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Install and run Ollama
curl https://ollama.ai/install.sh | sh
ollama serve &
ollama pull mistral

# Frontend setup
cd ../frontend
npm install
npm run build
```

### Step 4: Setup Systemd Services

**Backend Service** (`/etc/systemd/system/agribrain-backend.service`):

```ini
[Unit]
Description=AgriBrain Backend API
After=network.target

[Service]
Type=simple
User=agribrain
WorkingDirectory=/home/agribrain/agribrain/backend
Environment="PATH=/home/agribrain/agribrain/backend/venv/bin"
ExecStart=/home/agribrain/agribrain/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

**Frontend Service** (`/etc/systemd/system/agribrain-frontend.service`):

```ini
[Unit]
Description=AgriBrain Frontend
After=network.target

[Service]
Type=simple
User=agribrain
WorkingDirectory=/home/agribrain/agribrain/frontend
Environment="NODE_ENV=production"
ExecStart=/usr/bin/npm start
Restart=always

[Install]
WantedBy=multi-user.target
```

**Enable and start services:**

```bash
sudo systemctl daemon-reload
sudo systemctl enable agribrain-backend agribrain-frontend
sudo systemctl start agribrain-backend agribrain-frontend
```

### Step 5: Setup Nginx Reverse Proxy

**Nginx Config** (`/etc/nginx/sites-available/agribrain`):

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

**Enable site and SSL:**

```bash
sudo ln -s /etc/nginx/sites-available/agribrain /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# Get free SSL certificate
sudo certbot --nginx -d yourdomain.com
```

---

## 🌐 Domain Setup

### Point Your Domain to Server

1. Buy domain from Namecheap, GoDaddy, or Cloudflare
2. Add DNS A records:
   ```
   Type: A
   Name: @
   Value: YOUR_SERVER_IP
   
   Type: A
   Name: www
   Value: YOUR_SERVER_IP
   ```

3. Wait 5-30 minutes for DNS propagation

---

## 📊 Monitoring & Maintenance

### Setup Monitoring

```bash
# Install PM2 for process management (alternative to systemd)
npm install -g pm2

# Start applications
pm2 start "npm start" --name frontend --cwd /home/agribrain/agribrain/frontend
pm2 start "uvicorn app.main:app --host 0.0.0.0 --port 8000" --name backend --cwd /home/agribrain/agribrain/backend

# Save PM2 config
pm2 save
pm2 startup
```

### Check Logs

```bash
# Systemd services
sudo journalctl -u agribrain-backend -f
sudo journalctl -u agribrain-frontend -f

# PM2
pm2 logs
```

---

## 🔥 Quick Deploy Summary

**Fastest (5 minutes):**
1. Push to GitHub
2. Connect to Vercel (frontend)
3. Connect to Render (backend)
4. Update environment variables
✅ Done!

**Best for Learning (30 minutes):**
1. Get $5 VPS
2. Follow VPS deployment steps
3. Setup domain and SSL
✅ Full control!

---

## 💡 Tips

- Start with Vercel + Render free tier
- Upgrade to VPS when you need more control
- Use Docker for consistent deployments
- Always enable SSL/HTTPS
- Setup monitoring and backups
- Keep dependencies updated

## 🆘 Troubleshooting

**Backend won't start:**
- Check if Ollama is running: `ollama list`
- Verify Python version: `python3 --version`
- Check logs: `sudo journalctl -u agribrain-backend`

**Frontend can't reach backend:**
- Verify `NEXT_PUBLIC_API_URL` environment variable
- Check CORS settings in backend
- Test backend directly: `curl http://localhost:8000`

**Port conflicts:**
- Check what's using ports: `sudo lsof -i :3000` or `sudo lsof -i :8000`
- Change ports in configs if needed

---

**Need help?** Open an issue on GitHub!
