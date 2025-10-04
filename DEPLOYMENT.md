# 🚀 KVGCEOSC Sponsorship Email App - Deployment Guide

Your Flask application is now on GitHub and ready to be hosted! Here are multiple hosting options with step-by-step instructions.

## 📋 Repository Information
- **GitHub URL**: https://github.com/Nikhil-ui344/Mail.git
- **Status**: ✅ Code pushed successfully
- **Files**: All deployment files ready

## 🌐 Hosting Options

### 1. 🚀 **Railway (Recommended - Free & Easy)**

Railway is perfect for Flask apps and offers generous free tier.

#### Steps:
1. **Sign up**: Go to [railway.app](https://railway.app)
2. **Connect GitHub**: Sign in with your GitHub account
3. **Deploy from GitHub**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your `Mail` repository
4. **Environment Variables**:
   ```env
   SENDER_EMAIL=your-gmail@gmail.com
   SENDER_NAME=Your Name
   SENDER_PASSWORD=your16charapppassword
   ORG_NAME=KVGCE Open Source Community (KVGCEOSC)
   ORG_FULL_NAME=KVG College of Engineering, Sullia
   ORG_EMAIL=kvgceoscsullia@gmail.com
   ORG_WEBSITE=www.kvgceosc.org
   FLASK_ENV=production
   ```
5. **Deploy**: Railway will automatically deploy your app!

#### ✅ **Railway Benefits**:
- ✅ Free tier with good limits
- ✅ Automatic deployments from GitHub
- ✅ Custom domains supported
- ✅ Easy environment variable management
- ✅ No credit card required for free tier

---

### 2. 🟣 **Heroku (Popular Choice)**

#### Steps:
1. **Sign up**: Go to [heroku.com](https://heroku.com)
2. **Install Heroku CLI**: Download from [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
3. **Login**: `heroku login`
4. **Create app**: `heroku create kvgceosc-sponsorship-app`
5. **Set environment variables**:
   ```bash
   heroku config:set SENDER_EMAIL=your-gmail@gmail.com
   heroku config:set SENDER_NAME="Your Name"
   heroku config:set SENDER_PASSWORD=your16charapppassword
   heroku config:set ORG_NAME="KVGCE Open Source Community (KVGCEOSC)"
   heroku config:set ORG_FULL_NAME="KVG College of Engineering, Sullia"
   heroku config:set ORG_EMAIL=kvgceoscsullia@gmail.com
   heroku config:set ORG_WEBSITE=www.kvgceosc.org
   heroku config:set FLASK_ENV=production
   ```
6. **Deploy**: 
   ```bash
   git push heroku main
   ```

#### ⚠️ **Note**: Heroku removed free tier. Requires paid plan ($7/month minimum).

---

### 3. 🔷 **Render (Free Alternative)**

#### Steps:
1. **Sign up**: Go to [render.com](https://render.com)
2. **Connect GitHub**: Link your GitHub account
3. **Create Web Service**:
   - Select your `Mail` repository
   - Choose "Web Service"
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
4. **Environment Variables**: Add the same variables as above
5. **Deploy**: Render will build and deploy automatically

---

### 4. ⚡ **Vercel (For Static + Serverless)**

#### Steps:
1. **Sign up**: Go to [vercel.com](https://vercel.com)
2. **Import Project**: Connect GitHub and import `Mail` repository
3. **Configure**: 
   - Framework: Other
   - Build Command: `pip install -r requirements.txt`
   - Output Directory: Leave empty
4. **Environment Variables**: Add all the variables
5. **Deploy**: Vercel will deploy automatically

---

## 🔧 Environment Variables Setup

For **any hosting platform**, you'll need to set these environment variables:

### ✅ **Required Variables**:
```env
SENDER_EMAIL=your-gmail@gmail.com
SENDER_NAME=Your Name
SENDER_PASSWORD=your16charapppassword
```

### 🎯 **Organization Variables** (Optional - defaults provided):
```env
ORG_NAME=KVGCE Open Source Community (KVGCEOSC)
ORG_FULL_NAME=KVG College of Engineering, Sullia
ORG_EMAIL=kvgceoscsullia@gmail.com
ORG_WEBSITE=www.kvgceosc.org
```

### 🚀 **Production Variables**:
```env
FLASK_ENV=production
PORT=5000
```

---

## 🛡️ **Security Checklist**

- ✅ **`.env` file ignored**: Your local credentials won't be pushed to GitHub
- ✅ **Environment variables**: All sensitive data configured on hosting platform
- ✅ **Gmail App Password**: Using secure App Password instead of regular password
- ✅ **HTTPS**: All hosting platforms provide SSL certificates automatically

---

## 🔍 **Testing Your Deployed App**

After deployment:

1. **Visit your app URL** (provided by hosting platform)
2. **Test the form**: 
   - Enter a test email address
   - Enter a company name
   - Click "Send Sponsorship Email"
3. **Check for success message**
4. **Verify email received** in the recipient's inbox

---

## 🚨 **Troubleshooting**

### Common Issues:

#### 1. **Environment Variables Not Set**
- **Error**: "Missing required environment variables"
- **Solution**: Check all required variables are set in hosting platform

#### 2. **Gmail Authentication Failed**
- **Error**: "Authentication failed"
- **Solution**: 
  - Verify Gmail App Password is correct
  - Ensure 2FA is enabled on Gmail
  - Generate new App Password if needed

#### 3. **Build Failures**
- **Error**: Build/deployment fails
- **Solution**: 
  - Check `requirements.txt` is correct
  - Ensure Python version matches `runtime.txt`
  - Check hosting platform logs

---

## 📱 **Recommended Hosting Platform**

### 🏆 **Railway** (Best Choice for Beginners)
- ✅ **Free tier**: Generous limits
- ✅ **Easy setup**: Connect GitHub and deploy
- ✅ **Auto-deployments**: Updates automatically when you push to GitHub
- ✅ **Environment variables**: Easy to manage in dashboard
- ✅ **Custom domains**: Free custom domain support

**Get started**: [railway.app](https://railway.app)

---

## 🎉 **Next Steps**

1. **Choose a hosting platform** (Railway recommended)
2. **Set up environment variables** with your Gmail credentials
3. **Deploy and test** your application
4. **Share the URL** with your team for sending sponsorship emails!

Your KVGCEOSC sponsorship email application is now ready for the world! 🌍

---

## 📞 **Support**

If you need help with deployment:
- Check the hosting platform's documentation
- Review the application logs for error messages
- Ensure all environment variables are correctly set
- Test Gmail credentials locally first

**Happy Hosting!** 🚀