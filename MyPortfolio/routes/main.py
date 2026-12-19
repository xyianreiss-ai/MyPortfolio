
import os
import smtplib
import ssl
import traceback

from email.message import EmailMessage
from flask import Blueprint, render_template, request, redirect, url_for, flash

main_bp = Blueprint("main", __name__)

RECEIVER_EMAIL = "xyianogalesco@gmail.com"


@main_bp.route("/")
def home():
    return render_template("index.html")


@main_bp.route("/contact", methods=["POST"])
def contact():
    print("HELLO! CONTACT ROUTE WAS CALLED!")
    print("========== CONTACT FORM ROUTE REACHED ==========")

    name = request.form.get("name", "").strip()
    sender_email = request.form.get("email", "").strip()
    subject = request.form.get("subject", "").strip()
    message = request.form.get("message", "").strip()

    if not all([name, sender_email, subject, message]):
        print("ERROR: Some form fields are empty.")
        flash("Please complete all fields.", "error")
        return redirect(url_for("main.home") + "#contact")

    smtp_server = os.environ.get("SMTP_SERVER")
    smtp_port = int(os.environ.get("SMTP_PORT", "465"))
    smtp_email = os.environ.get("SMTP_EMAIL")
    smtp_password = os.environ.get("SMTP_PASSWORD")

    if not all([smtp_server, smtp_email, smtp_password]):
        print("ERROR: Email configuration is missing.")
        flash("Email configuration is missing.", "error")
        return redirect(url_for("main.home") + "#contact")

    email_message = EmailMessage()
    email_message["Subject"] = f"Portfolio Message: {subject}"
    email_message["From"] = smtp_email
    email_message["To"] = RECEIVER_EMAIL
    email_message["Reply-To"] = sender_email

    email_message.set_content(f"""
NEW MESSAGE FROM YOUR PORTFOLIO

Name: {name}
Visitor Email: {sender_email}
Subject: {subject}

Message:
{message}
""")

    try:
        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            smtp_server,
            smtp_port,
            timeout=20,
            context=context
        ) as server:
            server.login(smtp_email, smtp_password)
            server.send_message(email_message)

        print("SUCCESS: Email sent!")
        flash("Your message has been sent successfully!", "success")

    except Exception as error:
        print("\n========== EMAIL SENDING ERROR ==========")
        print("Error:", repr(error))
        traceback.print_exc()
        print("======================================\n")

        flash("Unable to send your message. Please try again.", "error")

    return redirect(url_for("main.home") + "#contact")
