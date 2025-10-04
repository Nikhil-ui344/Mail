
from flask import Flask, render_template, request, flash, redirect, url_for
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.urandom(24)

# Email Configuration - All from environment variables for security
SENDER_EMAIL = os.getenv('SENDER_EMAIL')
SENDER_NAME = os.getenv('SENDER_NAME') 
SENDER_PASSWORD = os.getenv('SENDER_PASSWORD', '').replace(' ', '')

# Organization Configuration
ORG_NAME = os.getenv('ORG_NAME', 'KVGCE Open Source Community (KVGCEOSC)')
ORG_FULL_NAME = os.getenv('ORG_FULL_NAME', 'KVG College of Engineering, Sullia')
ORG_EMAIL = os.getenv('ORG_EMAIL', 'kvgceoscsullia@gmail.com')
ORG_WEBSITE = os.getenv('ORG_WEBSITE', 'www.kvgceosc.org')

# Gmail SMTP Settings
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587

# Validate required configuration
def validate_configuration():
    """Validate that all required environment variables are set."""
    missing = []
    if not SENDER_EMAIL:
        missing.append('SENDER_EMAIL')
    if not SENDER_NAME:
        missing.append('SENDER_NAME') 
    if not SENDER_PASSWORD:
        missing.append('SENDER_PASSWORD')
    
    if missing:
        raise ValueError(f"Missing required environment variables: {', '.join(missing)}")

# Validate configuration on startup
validate_configuration()


def create_email_content(company_name, sender_name):
    """
    Create KVGCEOSC sponsorship email content with both plain text and HTML versions.
    
    Args:
        company_name (str): Name of the company
        sender_name (str): Name of the sender
        
    Returns:
        tuple: (plain_text_body, html_body)
    """
    plain_text_body = f"""Respected {company_name} Team,

Warm greetings from the {ORG_NAME}, {ORG_FULL_NAME}!

We are a passionate student-driven community dedicated to fostering innovation, collaboration, and learning among young technologists. As part of our mission, we are organizing a Tech Event that will bring together hundreds of creative minds eager to solve real-world challenges and showcase their talent.

We would be truly delighted if {company_name} could join us as a sponsor for this initiative. Your partnership will not only support the participants but also bring you high-level visibility and recognition:

BENEFITS FOR YOUR COMPANY:
• Prominent Branding – Company showcased on all event materials (banners, posters, digital campaigns, presentations, social media)
• Priority Promotion – Dedicated announcements and spotlight sessions highlighting your company's role in powering innovation
• Lasting Recognition – Mentions in community updates, post-event reports, and online archives for long-term brand recall
• Direct Engagement – Opportunity to connect with highly motivated students and future professionals
• Community Impact – Position your brand as a key supporter of technology, innovation, and youth empowerment

Your sponsorship will directly help us provide participants with essential resources, infrastructure, and support throughout the event. We humbly request your kind support to make this initiative a grand success.

We would be happy to discuss sponsorship opportunities and tailor a partnership that brings maximum value to your brand.

Looking forward to your positive response.

Warm regards,
{ORG_NAME} Team

📧 Contact: {ORG_EMAIL}
🌐 Website: {ORG_WEBSITE}
🏫 {ORG_NAME}
   {ORG_FULL_NAME}"""

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;">
        <div style="border-left: 4px solid #007bff; padding-left: 20px; margin-bottom: 20px;">
            <h2 style="color: #007bff; margin: 0;">Partnership Opportunity</h2>
        </div>
        
        <p>Respected <strong>{company_name}</strong> Team,</p>
        
        <p>Warm greetings from the <strong>{ORG_NAME}</strong>, {ORG_FULL_NAME}!</p>
        
        <p>We are a passionate student-driven community dedicated to fostering innovation, collaboration, and learning among young technologists. As part of our mission, we are organizing a <strong>Tech Event</strong> that will bring together hundreds of creative minds eager to solve real-world challenges and showcase their talent.</p>
        
        <p>We would be truly delighted if <strong>{company_name}</strong> could join us as a sponsor for this initiative. Your partnership will not only support the participants but also bring you high-level visibility and recognition:</p>
        
        <div style="background-color: #f8f9fa; padding: 20px; border-radius: 8px; margin: 20px 0;">
            <h3 style="color: #28a745; margin-top: 0;">🎯 BENEFITS FOR YOUR COMPANY:</h3>
            <ul style="list-style-type: none; padding-left: 0;">
                <li style="margin-bottom: 10px;">. <strong>Prominent Branding</strong> – Company showcased on all event materials (banners, posters, digital campaigns, presentations, social media)</li>
                <li style="margin-bottom: 10px;">. <strong>Priority Promotion</strong> – Dedicated announcements and spotlight sessions highlighting your company's role in powering innovation</li>
                <li style="margin-bottom: 10px;">. <strong>Lasting Recognition</strong> – Mentions in community updates, post-event reports, and online archives for long-term brand recall</li>
                <li style="margin-bottom: 10px;">. <strong>Direct Engagement</strong> – Opportunity to connect with highly motivated students and future professionals</li>
                <li style="margin-bottom: 10px;">. <strong>Community Impact</strong> – Position your brand as a key supporter of technology, innovation, and youth empowerment</li>
            </ul>
        </div>
        
        <p>Your sponsorship will directly help us provide participants with essential resources, infrastructure, and support throughout the event. We humbly request your kind support to make this initiative a grand success.</p>
        
        <p>We would be happy to discuss sponsorship opportunities and tailor a partnership that brings maximum value to your brand.</p>
        
        <p><strong>Looking forward to your positive response.</strong></p>
        
        <div style="margin-top: 30px; padding: 20px; background-color: #e9ecef; border-radius: 8px;">
            <p style="margin: 0;"><strong>Warm regards,</strong><br>
            <strong>{ORG_NAME} Team</strong></p>
            
            <div style="margin-top: 15px; font-size: 14px; color: #666;">
                📧 <strong>Contact:</strong> {ORG_EMAIL}<br>
                🌐 <strong>Website:</strong> {ORG_WEBSITE}<br>
                🏫 <strong>{ORG_NAME}</strong><br>
                &nbsp;&nbsp;&nbsp;&nbsp;{ORG_FULL_NAME}
            </div>
        </div>
    </body>
    </html>
    """
    
    return plain_text_body, html_body


def send_email(receiver_email, company_name):
    """
    Send email via Gmail SMTP.
    
    Args:
        receiver_email (str): Recipient's email address
        company_name (str): Company name for email content
        
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    try:
        # Create email subject
        subject = f"Partnership Opportunity for Our Upcoming Tech Event"
        
        # Generate email content
        plain_text_body, html_body = create_email_content(company_name, SENDER_NAME)
        
        # Create multipart message
        msg = MIMEMultipart('alternative')
        msg['From'] = f"{SENDER_NAME} <{SENDER_EMAIL}>"
        msg['To'] = receiver_email
        msg['Subject'] = subject
        
        # Attach both plain text and HTML parts
        msg.attach(MIMEText(plain_text_body, 'plain'))
        msg.attach(MIMEText(html_body, 'html'))
        
        # Send email via Gmail SMTP
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()  # Enable TLS encryption
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, receiver_email, msg.as_string())
            
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"SMTP Authentication Error: {e}")
        return False
        
    except smtplib.SMTPException as e:
        print(f"SMTP Error: {e}")
        return False
        
    except Exception as e:
        print(f"General Error: {e}")
        return False


def validate_inputs(receiver_email, company_name):
    """
    Validate form inputs.
    
    Args:
        receiver_email (str): Email address to validate
        company_name (str): Company name to validate
        
    Returns:
        str or None: Error message if validation fails, None if valid
    """
    if not receiver_email or not company_name:
        return 'All fields are required.'
    
    if len(SENDER_PASSWORD) != 16:
        return 'Gmail App Password is not configured correctly.'
    
    if '@' not in receiver_email or '.' not in receiver_email.split('@')[1]:
        return 'Please enter a valid email address.'
    
    return None


@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Main route handler for the email form.
    """
    if request.method == 'POST':
        # Get form data
        receiver_email = request.form.get('receiver_email', '').strip()
        company_name = request.form.get('company_name', '').strip()
        
        # Validate inputs
        error_message = validate_inputs(receiver_email, company_name)
        if error_message:
            flash(error_message, 'danger')
            return redirect(url_for('index'))
        
        # Send email
        if send_email(receiver_email, company_name):
            flash(f'Email sent successfully to {receiver_email}!', 'success')
        else:
            flash('Failed to send email. Please check your Gmail configuration.', 'danger')
        
        return redirect(url_for('index'))
    
    # GET request - show the form
    return render_template('index.html')


if __name__ == '__main__':
    # Get port from environment variable for hosting platforms
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    
    # Display configuration info
    print("=" * 50)
    print("KVGCEOSC Sponsorship Email Application")
    print("=" * 50)
    print(f"Sender Email: {SENDER_EMAIL}")
    print(f"Sender Name: {SENDER_NAME}")
    print(f"Organization: {ORG_NAME}")
    print(f"SMTP Server: {SMTP_SERVER}:{SMTP_PORT}")
    print(f"App Password: {'✓ Configured' if len(SENDER_PASSWORD) == 16 else '✗ Not Configured'}")
    print(f"Environment: {'Development' if debug_mode else 'Production'}")
    print(f"Port: {port}")
    print("=" * 50)
    
    # Run the Flask app
    app.run(debug=debug_mode, host='0.0.0.0', port=port)
