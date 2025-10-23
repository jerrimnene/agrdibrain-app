# 🚀 VPS Quick Deploy - AgriBrain

Deploy your entire AgriBrain app in **15 minutes** on a single VPS server.

## 💰 Get a VPS (Choose One):

### Best Options for Zimbabwe:
1. **Hetzner** (Germany/SA) - €4.51/month (~$5) ⭐ Recommended
   - https://www.hetzner.com/cloud
   - 2GB RAM, 20GB SSD, Ubuntu 22.04
   
2. **DigitalOcean** - $6/month
   - https://www.digitalocean.com
   - 1GB RAM, 25GB SSD, Ubuntu 22.04
   
3. **Linode** - $5/month
   - https://www.linode.com
   - 1GB RAM, 25GB SSD, Ubuntu 22.04

4. **Vultr** - $5/month
   - https://www.vultr.com
   - 1GB RAM, 25GB SSD, Ubuntu 22.04

## 📋 Requirements:
- Ubuntu 22.04 LTS (most VPS providers offer this)
- At least 2GB RAM (1GB might work but 2GB recommended for Ollama)
- Root or sudo access

---

## ⚡ One-Command Deployment

### Step 1: Create & Access Your VPS

After creating your VPS, you'll get:
- **IP Address**: e.g., `123.45.67.89`
- **Root Password** or SSH key

SSH into your server:
```bash
ssh root@YOUR_SERVER_IP
# Enter password when prompted
```

### Step 2: Clone Your Repository

```bash
# Install git if not already installed
apt install -y git

# Clone your repository
git clone https://github.com/YOUR_USERNAME/agribrain.git
cd agribrain
```

### Step 3: Run the Deploy Script

```bash
# Make the script executable
chmod +x deploy-vps.sh

# Run deployment (takes 10-15 minutes)
./deploy-vps.sh
```

**That's it!** ☕ Get some coffee while it installs.

The script will:
1. ✅ Update Ubuntu packages
2. ✅ Install Python, Node.js, Nginx
3. ✅ Install Ollama and pull Mistral model (~4GB download)
4. ✅ Setup backend with ChromaDB
5. ✅ Build and configure frontend
6. ✅ Create systemd services
7. ✅ Configure Nginx reverse proxy
8. ✅ Setup firewall

### Step 4: Access Your App

When complete, you'll see:
```
✅ 🎉 DEPLOYMENT COMPLETE! 🎉
🌍 Your AgriBrain is now live at:
   http://123.45.67.89
```

Open that URL in your browser - **your app is live!** 🎉

---

## 🌐 Add a Custom Domain (Optional)

### Step 1: Point Domain to Server

In your domain registrar (Namecheap, Cloudflare, etc):

1. Add **A Record**:
   - Type: `A`
   - Name: `@`
   - Value: `YOUR_SERVER_IP`
   - TTL: `Auto` or `3600`

2. Add **A Record** for www:
   - Type: `A`
   - Name: `www`
   - Value: `YOUR_SERVER_IP`
   - TTL: `Auto` or `3600`

Wait 5-30 minutes for DNS propagation.

### Step 2: Update Nginx Config

```bash
# Edit Nginx config
sudo nano /etc/nginx/sites-available/agribrain

# Change this line:
server_name _;

# To your domain:
server_name yourdomain.com www.yourdomain.com;

# Save (Ctrl+O, Enter, Ctrl+X)

# Restart Nginx
sudo systemctl restart nginx
```

### Step 3: Add Free SSL (HTTPS)

```bash
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

Follow prompts - SSL will auto-renew every 90 days!

Now visit: `https://yourdomain.com` 🔒

---

## 🛠️ Common Commands

### Check Services Status
```bash
sudo systemctl status agribrain-backend
sudo systemctl status agribrain-frontend
```

### View Live Logs
```bash
# Backend logs
sudo journalctl -u agribrain-backend -f

# Frontend logs
sudo journalctl -u agribrain-frontend -f
```

### Restart Services
```bash
sudo systemctl restart agribrain-backend
sudo systemctl restart agribrain-frontend
```

### Update Your App
```bash
cd ~/agribrain
git pull origin main

# Rebuild frontend
cd frontend
npm run build

# Restart services
sudo systemctl restart agribrain-backend agribrain-frontend
```

### Stop Services
```bash
sudo systemctl stop agribrain-backend agribrain-frontend
```

### Start Services
```bash
sudo systemctl start agribrain-backend agribrain-frontend
```

---

## 🔍 Troubleshooting

### Backend not working?
```bash
# Check backend logs
sudo journalctl -u agribrain-backend -n 50

# Check if Ollama is running
systemctl status ollama
ollama list

# Restart Ollama
sudo systemctl restart ollama

# Restart backend
sudo systemctl restart agribrain-backend
```

### Frontend not loading?
```bash
# Check frontend logs
sudo journalctl -u agribrain-frontend -n 50

# Check if port 3000 is listening
sudo lsof -i :3000

# Restart frontend
sudo systemctl restart agribrain-frontend
```

### Nginx errors?
```bash
# Test Nginx config
sudo nginx -t

# Check Nginx logs
sudo tail -f /var/log/nginx/error.log

# Restart Nginx
sudo systemctl restart nginx
```

### Out of memory?
```bash
# Check memory usage
free -h

# Add swap space (if needed)
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

---

## 📊 Monitoring

### Check Resource Usage
```bash
# CPU and memory
htop

# Disk space
df -h

# Check all services
sudo systemctl --state=running | grep agribrain
```

### Setup Uptime Monitoring (Optional)

Use free services:
- **UptimeRobot** (https://uptimerobot.com) - Free, checks every 5 min
- **Better Uptime** (https://betteruptime.com) - Free tier available

---

## 💾 Backup

### Backup Important Data
```bash
# Backup vector database
sudo tar -czf agribrain-backup-$(date +%Y%m%d).tar.gz \
  ~/agribrain/vector_store \
  ~/agribrain/backend/data

# Download to your computer using SCP
# On your local machine:
scp root@YOUR_SERVER_IP:~/agribrain-backup-*.tar.gz ./
```

---

## 💡 Optimization Tips

### 1. Use PM2 Instead of Systemd (Optional)
```bash
npm install -g pm2

# Stop systemd services
sudo systemctl stop agribrain-backend agribrain-frontend
sudo systemctl disable agribrain-backend agribrain-frontend

# Start with PM2
cd ~/agribrain/backend
pm2 start "venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000" --name backend

cd ~/agribrain/frontend
pm2 start "npm start" --name frontend

# Save PM2 config
pm2 save
pm2 startup
```

### 2. Enable Gzip Compression in Nginx
Add to `/etc/nginx/nginx.conf` in http block:
```nginx
gzip on;
gzip_vary on;
gzip_proxied any;
gzip_comp_level 6;
gzip_types text/plain text/css text/xml text/javascript application/json application/javascript application/xml+rss;
```

### 3. Setup Logrotate
```bash
sudo tee /etc/logrotate.d/agribrain > /dev/null <<EOF
/var/log/nginx/*.log {
    daily
    missingok
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 www-data adm
    sharedscripts
    postrotate
        systemctl reload nginx > /dev/null
    endscript
}
EOF
```

---

## 🎯 Success Checklist

- ✅ VPS created and accessible via SSH
- ✅ Deploy script ran successfully
- ✅ App accessible via http://YOUR_IP
- ✅ AI chat works (tests Ollama + ChromaDB)
- ✅ Market prices load (tests backend API)
- ✅ Calculator works (tests frontend)
- ✅ Domain pointed (optional)
- ✅ SSL enabled (optional)

---

## 📞 Need Help?

If you get stuck:
1. Check the troubleshooting section above
2. View logs: `sudo journalctl -u agribrain-backend -f`
3. Test backend directly: `curl http://localhost:8000/markets`
4. Open an issue on GitHub

---

**Time to Deploy: 15 minutes** ⏱️  
**Monthly Cost: $5-6** 💰  
**Uptime: 99.9%** ✅
