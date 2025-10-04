# KVGCE Open Source Community - Sponsorship Email Sender

A Flask web application for KVGCEOSC to send professional sponsorship request emails to potential partners for tech events through Gmail SMTP.

## 🎯 Purpose

This application helps **KVGCE Open Source Community (KVGCEOSC)** efficiently reach out to potential sponsors for tech events, providing a streamlined way to send personalized sponsorship proposals.

## 🌟 Features

- 🌐 **Simple Web Interface**: Clean, responsive form for email input
- 📧 **Gmail Integration**: Secure SMTP connection with Gmail using App Passwords
- 🎨 **Dual Format Emails**: Automatically generates both HTML and plain text versions
- 🔒 **Secure Configuration**: Environment variables for sensitive credentials
- ✅ **Input Validation**: Form validation and error handling
- 📱 **Responsive Design**: Modern Bootstrap UI with mobile support
- 🏢 **Personalized Content**: Dynamic company name integration

## 📧 Email Template

### Subject
```
Partnership Opportunity for Our Upcoming Tech Event
```

### Professional Sponsorship Email Structure

The application sends a comprehensive sponsorship request with the following components:

#### **🎯 Opening & Introduction**
- Warm greetings from KVGCE Open Source Community
- Brief introduction of the community and its mission
- Description of the upcoming tech event

#### **🏢 Sponsorship Benefits Offered**
- **Prominent Branding**: Company showcase on all event materials
- **Priority Promotion**: Dedicated announcements and spotlight sessions
- **Lasting Recognition**: Long-term brand visibility in community updates
- **Direct Engagement**: Connection with motivated students and professionals
- **Community Impact**: Positioning as supporter of innovation and education

#### **📞 Call to Action**
- Request for partnership support
- Offer to discuss tailored sponsorship opportunities
- Professional closing with contact information

#### **📧 Complete Email Preview**
```
Respected [Company Name] Team,

Warm greetings from the KVGCE Open Source Community (KVGCEOSC), 
KVG College of Engineering, Sullia!

We are a passionate student-driven community dedicated to fostering 
innovation, collaboration, and learning among young technologists. 
As part of our mission, we are organizing a Tech Event that will bring 
together hundreds of creative minds eager to solve real-world challenges 
and showcase their talent.

We would be truly delighted if [Company Name] could join us as a sponsor 
for this initiative. Your partnership will not only support the participants 
but also bring you high-level visibility and recognition:

🎯 BENEFITS FOR YOUR COMPANY:
• Prominent Branding – Company showcased on all event materials 
  (banners, posters, digital campaigns, presentations, social media)
• Priority Promotion – Dedicated announcements and spotlight sessions 
  highlighting your company's role in powering innovation
• Lasting Recognition – Mentions in community updates, post-event reports, 
  and online archives for long-term brand recall
• Direct Engagement – Opportunity to connect with highly motivated 
  students and future professionals
• Community Impact – Position your brand as a key supporter of technology, 
  innovation, and youth empowerment

Your sponsorship will directly help us provide participants with essential 
resources, infrastructure, and support throughout the event. We humbly 
request your kind support to make this initiative a grand success.

We would be happy to discuss sponsorship opportunities and tailor a 
partnership that brings maximum value to your brand.

Looking forward to your positive response.

Warm regards,
KVGCEOSC Team

📧 Contact: kvgceoscsullia@gmail.com
🌐 Website: www.kvgceosc.org
🏫 KVGCE Open Source Community (KVGCEOSC)
   KVG College of Engineering, Sullia
```

## 🚀 Setup Instructions

### 1. Prerequisites
- Python 3.7 or higher
- Gmail account with 2-Factor Authentication enabled

### 2. Gmail App Password Setup
1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable **2-Step Verification** if not already enabled
3. Go to [App Passwords](https://myaccount.google.com/apppasswords)
4. Generate an App Password for "Mail"
5. Copy the 16-character password (e.g., `abcd efgh ijkl mnop`)

### 3. Installation
1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 4. Configuration
Create a `.env` file in the project root:
```env
SENDER_EMAIL=your-gmail@gmail.com
SENDER_NAME=Your Name
SENDER_PASSWORD=your16charapppassword
```

### 5. Run the Application
```bash
python app.py
```

The application will be available at: **http://127.0.0.1:5000**

## 📁 Project Structure

```
e:/Mail/
├── app.py              # Main Flask application
├── .env               # Environment variables (not in git)
├── .env.example       # Configuration template
├── requirements.txt   # Python dependencies
├── README.md          # Documentation (this file)
├── templates/
│   └── index.html     # Web form template
└── .venv/             # Virtual environment (optional)
```

## 📋 Usage Guide

1. **Start the Application**: Run `python app.py`
2. **Open Browser**: Navigate to `http://127.0.0.1:5000`
3. **Fill the Form**:
   - Enter recipient's email address (potential sponsor)
   - Enter company name (will be personalized in email)
4. **Send Email**: Click "Send Proposal Email"
5. **Confirmation**: Success/error message will be displayed

## 🔒 Security Features

- ✅ Environment variables for sensitive data
- ✅ Gmail App Password authentication
- ✅ TLS encryption for SMTP connection
- ✅ Input validation and sanitization
- ✅ No hardcoded credentials

## 🛠️ Troubleshooting

### Authentication Errors
- Ensure 2-Factor Authentication is enabled on Gmail
- Generate a fresh App Password
- Verify the App Password is exactly 16 characters
- Check that the `.env` file is properly configured

### Connection Issues
- Verify internet connection
- Check Gmail SMTP settings (smtp.gmail.com:587)
- Ensure TLS is supported

### Email Not Received
- Check recipient's spam folder
- Verify recipient email address is correct
- Check Gmail's sent folder to confirm email was sent

## ⚙️ Technical Details

- **Framework**: Flask 3.0.0
- **Email Library**: Python's built-in `smtplib` and `email` modules
- **SMTP Server**: Gmail (smtp.gmail.com:587)
- **Security**: TLS encryption, App Password authentication
- **Frontend**: Bootstrap 5.3.2 with custom styling
- **Configuration**: python-dotenv for environment management

## 👥 About KVGCEOSC

**KVGCE Open Source Community (KVGCEOSC)** is a student-driven initiative at KVG College of Engineering, Sullia, dedicated to:

- 🚀 Fostering innovation and collaboration among students
- 💻 Promoting open-source technologies and practices
- 🎓 Organizing tech events and workshops
- 🤝 Building connections between academia and industry
- 🌟 Empowering the next generation of technologists

**Contact Information:**
- 📧 Email: kvgceoscsullia@gmail.com
- 🌐 Website: www.kvgceosc.org
- 🏫 Institution: KVG College of Engineering, Sullia

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support

For issues or questions:
1. Check the troubleshooting section above
2. Contact KVGCEOSC team at kvgceoscsullia@gmail.com
3. Create an issue in the project repository

---
*Made with ❤️ by KVGCE Open Source Community*