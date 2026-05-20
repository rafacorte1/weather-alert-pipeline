import smtplib
from email.mime.text import MIMEText
from config import THRESHOLDS, EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER
from src.database import save_alert
import pandas as pd

def check_and_alert(records: list):
    for r in records:
        checks = [
            ("High Temperature", r["temp"], THRESHOLDS["temp_max"], r["temp"] > THRESHOLDS["temp_max"]),
            ("Low Temperature",  r["temp"], THRESHOLDS["temp_min"], r["temp"] < THRESHOLDS["temp_min"]),
            ("High Humidity",    r["humidity"], THRESHOLDS["humidity_max"], r["humidity"] > THRESHOLDS["humidity_max"]),
            ("High Wind Speed",  r["wind_speed"], THRESHOLDS["wind_speed_max"], r["wind_speed"] > THRESHOLDS["wind_speed_max"]),
        ]
        for alert_type, value, threshold, triggered in checks:
            if triggered:
                alert = {
                    "city": r["city"],
                    "alert_type": alert_type,
                    "value": value,
                    "threshold": threshold,
                    "timestamp": pd.Timestamp.now()
                }
                save_alert(alert)
                send_email(alert)

def send_email(alert: dict):
    subject = f"⚠️ Weather Alert: {alert['alert_type']} in {alert['city']}"
    body = f"""
    Weather Alert Triggered!

    City       : {alert['city']}
    Alert Type : {alert['alert_type']}
    Value      : {alert['value']:.1f}
    Threshold  : {alert['threshold']}
    Time       : {alert['timestamp']}
    """
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())