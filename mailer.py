import pandas as pd
from flask import Flask
from dotenv import load_dotenv
from flask_mail import Mail,Message
import os
import hashlib
import config

load_dotenv()

app = Flask(__name__)
app.config.from_object(config)

df = pd.read_excel(os.getenv("DATA_PATH"))

mail = Mail(app)

def generate_code(seed):
    return hashlib.sha256(seed.encode()).hexdigest()[:8] 

def send_mail(user_email, unqCode, mail):
    msg = Message(
        subject="***DO NOT SHARE THE ONE-TIME USE CODE***",
        sender=os.getenv("MAIL_NAME"),
        recipients=[user_email]
    )
    msg.body = f"Your Unique Code is {unqCode}. Please do not share the code."
    # mail.send(msg)
    print(msg)


emails_list = df['email'].to_list()
name = df['name'].to_list()
faculty = df['faculty'].to_list()

seed = [x + '/' +y for x,y in zip(name,faculty)]

if __name__ == "__main__":
    with app.app_context(): 
        for i in range(len(emails_list)):
            unqCode = generate_code(seed[i])
            send_mail(emails_list[i],unqCode,mail)