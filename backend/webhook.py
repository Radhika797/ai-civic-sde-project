import requests

WEBHOOK_URL = "https://webhook.site/your-webhook-url"

def send_webhook(data: dict):
    """
    Sends complaint data to external system
    """
    try:
        requests.post(WEBHOOK_URL, json=data, timeout=5)
    except Exception as e:
        print("Webhook failed:", e)
