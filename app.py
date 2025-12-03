from flask import Flask, render_template, request, jsonify, send_from_directory
from datetime import datetime
import os
from pymongo import MongoClient
import smtplib
from email.message import EmailMessage

app = Flask(__name__, static_folder='static', template_folder='templates')

# MongoDB connection (replace with your actual connection string or set env variable)
MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
client = MongoClient(MONGODB_URI)
db = client['skinfotech_db']
contacts_collection = db['contacts']

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact', methods=['POST'])
def contact():
    data = request.form or request.json
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    # Basic fields validation
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')
    if not (name and email and message):
        return jsonify({'error': 'Missing required fields'}), 400
    contact_doc = {
        'name': name,
        'email': email,
        'message': message,
        'timestamp': datetime.utcnow()
    }
    contacts_collection.insert_one(contact_doc)
    # Send notification email
    try:
        msg = EmailMessage()
        msg['Subject'] = 'New Contact Message from Skinfotech Solution'
        msg['From'] = 'no-reply@skinfotech.com'
        msg['To'] = 'sarathkas55@gmail.com'
        msg.set_content(f"Name: {name}\nEmail: {email}\nMessage: {message}")
        # Configure SMTP server (example using Gmail SMTP - replace with real credentials)
        smtp_server = smtplib.SMTP('smtp.gmail.com', 587)
        smtp_server.starttls()
        smtp_server.login('your_email@gmail.com', 'your_app_password')
        smtp_server.send_message(msg)
        smtp_server.quit()
    except Exception as e:
        # Log the error (in production use proper logging)
        print(f"Failed to send email notification: {e}")
    return jsonify({'status': 'success'}), 200

# Serve static files (if any custom CSS or JS)
@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(app.static_folder, filename)

if __name__ == '__main__':
    # Enable debug mode for development; remove in production
    app.run(host='0.0.0.0', port=5000, debug=True)
