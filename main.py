# from datetime import date
from flask import Flask, render_template
from flask_bootstrap import Bootstrap5
##from flask_mail import Mail, Message
from flask_ckeditor import CKEditor
#import smtplib
from dotenv import load_dotenv
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()
app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get('FLASK_KEY')
ckeditor = CKEditor(app)
Bootstrap5(app)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get("DB_URI", "sqlite:///posts.db")



@app.route('/')
def home():
    return render_template("index.html")

@app.route('/about')
def about():
    return render_template('about.html')

# Contact route
# @app.route('/contact', methods=['GET', 'POST'])
# def contact():
#     if request.method == 'POST':
#         sender_name = request.form.get('name')
#         sender_email = request.form.get('email')
#         message_content = request.form.get('message')

#         msg = Message(
#             subject=f"New Contact Form Submission from {sender_name}",
#             recipients=["elliewiner3@gmail.com"],  # <-- where you want to receive messages
#             body=f"Name: {sender_name}\nEmail: {sender_email}\n\nMessage:\n{message_content}"
#         )

#         try:
#             mail.send(msg)
#             flash('Message sent successfully!', 'success')
#         except Exception as e:
#             logger.exception(f"Failed to send email: {e}")
#             flash('Failed to send message. Please try again later.', 'danger')

#         return redirect(url_for('contact'))

#     return render_template('contact.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')


if __name__ == "__main__":
    app.run(debug=True)