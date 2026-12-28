import os
import re
import smtplib
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for
from flask_mail import Mail, Message
load_dotenv()
import config

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.getenv('SECRET_KEY') or os.urandom(32),
    MAX_CONTENT_LENGTH=32768,
    MAIL_SERVER='smtp.gmail.com',
    MAIL_PORT=587,
    MAIL_USE_TLS=True,
    MAIL_USE_SSL=False,
    MAIL_USERNAME=os.getenv('MAIL_USERNAME', '').strip(),
    MAIL_PASSWORD=os.getenv('MAIL_PASSWORD', '').replace(' ', ''),
    MAIL_DEFAULT_SENDER=os.getenv('MAIL_USERNAME', '').strip(),
    MAIL_TIMEOUT=15,
    CONTACT_RECIPIENT=os.getenv('CONTACT_RECIPIENT', '').strip(),
)
mail = Mail(app)
STATIC = Path(app.static_folder)
def exists(path):
    return bool(path and (STATIC / path).is_file())
def safe_url(value):
    parsed = urlparse(value or '')
    return value if parsed.scheme in ('http', 'https') and parsed.netloc else ''
def smtp_ready():
    return all(app.config.get(key) for key in ('MAIL_USERNAME', 'MAIL_PASSWORD', 'CONTACT_RECIPIENT'))

@app.get('/')
def index():
    projects = [dict(p, github=safe_url(p.get('github')), demo=safe_url(p.get('demo')),
                     image_exists=exists(p.get('image')),
                     available_gallery=[x for x in p.get('gallery', []) if exists(x)])
                for p in config.PROJECTS]
    certificates = [dict(c, url=safe_url(c.get('url')) or
                         (url_for('static', filename=c['file']) if exists(c.get('file')) else ''))
                    for c in config.CERTIFICATES]
    return render_template('index.html', config=config, projects=projects, certificates=certificates,
                           exists=exists, linkedin=safe_url(config.LINKEDIN),
                           github=safe_url(config.GITHUB), email=config.EMAIL,
                           smtp_ready=smtp_ready(), year=datetime.now().year)

@app.post('/contact')
def contact():
    name, email, subject, message = (request.form.get(k, '').strip()
                                     for k in ('name', 'email', 'subject', 'message'))
    if (not all((name, email, subject, message)) or len(name) > 120 or len(email) > 254
            or len(subject) > 160 or len(message) > 5000
            or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', email)
            or any(c in name + email + subject for c in '\r\n')):
        flash('Please complete all fields and provide a valid email address.', 'error')
    elif not smtp_ready():
        flash('Message delivery is not configured yet. Please use the email address below.', 'error')
    else:
        try:
            msg = Message(subject='Portfolio enquiry: ' + subject,
                          recipients=[app.config['CONTACT_RECIPIENT']], reply_to=email,
                          body=f'From: {name} <{email}>\n\n{message}')
            mail.send(msg)
            flash('Thank you! Your message has been sent.', 'success')
        except (OSError, ValueError, smtplib.SMTPException):
            app.logger.exception('Contact email failed')
            flash('Sorry, your message could not be sent. Please try again or email me directly.', 'error')
    return redirect(url_for('index', _anchor='contact'))


if __name__ == '__main__':
    app.run(debug=False)
