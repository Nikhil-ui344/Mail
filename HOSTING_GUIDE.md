# Hosting Guide for KVGCEOSC Sponsorship Email App

## 🚀 Hosting Options Overview

### 1. **Heroku (Recommended for Beginners)**
- ✅ **Free tier available**
- ✅ **Easy deployment**
- ✅ **Built-in environment variables**
- ✅ **Automatic HTTPS**

### 2. **Railway**
- ✅ **Modern platform**
- ✅ **Easy GitHub integration**
- ✅ **Free tier**
- ✅ **Automatic deployments**

### 3. **Render**
- ✅ **Free static sites**
- ✅ **Easy setup**
- ✅ **GitHub integration**
- ✅ **Environment variables**

### 4. **PythonAnywhere**
- ✅ **Python-focused**
- ✅ **Free tier**
- ✅ **Web-based IDE**
- ✅ **Easy Flask deployment**

### 5. **Vercel**
- ✅ **Serverless**
- ✅ **Fast deployments**
- ✅ **GitHub integration**
- ✅ **Custom domains**

---

## 🎯 **RECOMMENDED: Heroku Deployment**

### Prerequisites
- Heroku account (free)
- Git installed
- Your Flask app ready

### Step 1: Prepare Your App for Heroku

Create these files in your project root:

#### `Procfile` (tells Heroku how to run your app)
```
web: python app.py
```

#### `runtime.txt` (specify Python version)
```
python-3.11.9
```

#### Update `requirements.txt` (add Gunicorn for production)
```
Flask==3.0.0
python-dotenv==1.0.0
gunicorn==21.2.0
```

#### Update `app.py` for production
```python
if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
```

### Step 2: Deploy to Heroku

1. **Install Heroku CLI**
   - Download from: https://devcenter.heroku.com/articles/heroku-cli

2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Create Heroku App**
   ```bash
   heroku create kvgceosc-email-sender
   ```

4. **Set Environment Variables**
   ```bash
   heroku config:set SENDER_EMAIL=your-email@gmail.com
   heroku config:set SENDER_NAME="Your Name"
   heroku config:set SENDER_PASSWORD=your16charapppassword
   heroku config:set ORG_NAME="KVGCE Open Source Community (KVGCEOSC)"
   heroku config:set ORG_FULL_NAME="KVG College of Engineering, Sullia"
   heroku config:set ORG_EMAIL=kvgceoscsullia@gmail.com
   heroku config:set ORG_WEBSITE=www.kvgceosc.org
   ```

5. **Deploy**
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

6. **Open Your App**
   ```bash
   heroku open
   ```

---

## 🚄 **Alternative: Railway Deployment**

### Step 1: Prepare for Railway

1. **Create `railway.toml`**
   ```toml
   [build]
   builder = "nixpacks"
   
   [deploy]
   startCommand = "python app.py"
   
   [env]
   PORT = "8080"
   ```

2. **Update `app.py` for Railway**
   ```python
   if __name__ == '__main__':
       import os
       port = int(os.environ.get('PORT', 8080))
       app.run(debug=False, host='0.0.0.0', port=port)
   ```

### Step 2: Deploy to Railway

1. **Visit**: https://railway.app
2. **Connect GitHub** repository
3. **Add Environment Variables** in Railway dashboard
4. **Deploy** automatically

---

## 🎨 **Alternative: Render Deployment**

### Step 1: Prepare for Render

1. **Create `render.yaml`**
   ```yaml
   services:
     - type: web
       name: kvgceosc-email-app
       env: python
       buildCommand: pip install -r requirements.txt
       startCommand: python app.py
       envVars:
         - key: PYTHON_VERSION
           value: 3.11.9
   ```

### Step 2: Deploy to Render

1. **Visit**: https://render.com
2. **Connect GitHub** repository
3. **Configure Environment Variables**
4. **Deploy**

---

## 📋 **Pre-Deployment Checklist**

### Required Files:
- ✅ `app.py` (main application)
- ✅ `requirements.txt` (dependencies)
- ✅ `Procfile` (for Heroku)
- ✅ `runtime.txt` (Python version)
- ✅ `.gitignore` (security)
- ✅ `README.md` (documentation)

### Environment Variables to Set:
- ✅ `SENDER_EMAIL`
- ✅ `SENDER_NAME`
- ✅ `SENDER_PASSWORD`
- ✅ `ORG_NAME`
- ✅ `ORG_FULL_NAME`
- ✅ `ORG_EMAIL`
- ✅ `ORG_WEBSITE`

### Security Check:
- ✅ No `.env` file in repository
- ✅ No hardcoded credentials
- ✅ All sensitive data in environment variables
- ✅ `.gitignore` properly configured

---

## 🌐 **Custom Domain Setup**

### For Heroku:
```bash
heroku domains:add www.kvgceosc-email.com
```

### For Railway/Render:
- Configure in dashboard
- Update DNS records
- Add CNAME record pointing to platform

---

## 🔧 **Troubleshooting**

### Common Issues:

1. **App won't start**
   - Check logs: `heroku logs --tail`
   - Verify environment variables
   - Check Python version compatibility

2. **Gmail authentication fails**
   - Verify App Password is set correctly
   - Check environment variable names
   - Ensure 2FA is enabled on Gmail

3. **Port binding errors**
   - Use `int(os.environ.get('PORT', 5000))`
   - Set host to `0.0.0.0`

---

## 💰 **Cost Comparison**

| Platform | Free Tier | Paid Plans | Best For |
|----------|-----------|------------|----------|
| Heroku | 550 hours/month | $7/month | Beginners |
| Railway | $5 credit | $5/month | Modern apps |
| Render | 750 hours/month | $7/month | Static + API |
| PythonAnywhere | Limited | $5/month | Python focus |
| Vercel | Unlimited static | $20/month | Serverless |

---

## 🎯 **Recommended Workflow**

1. **Start with Heroku** (easiest for beginners)
2. **Test thoroughly** with environment variables
3. **Set up custom domain** if needed
4. **Monitor usage** and upgrade if necessary
5. **Consider migration** to other platforms as you scale

Your KVGCEOSC email application will be live and accessible worldwide! 🌍