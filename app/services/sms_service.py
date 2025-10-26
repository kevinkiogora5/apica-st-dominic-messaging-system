import os
import requests
from dotenv import load_dotenv

load_dotenv()

class SMSService:
    def __init__(self):
        self.api_url = "https://sms.hostpinnacle.co.ke/api/services/sendsms/"
        self.api_key = os.getenv("HOSTPINNACLE_API_KEY")  # 🔑 API key from HostPinnacle
        self.partner_id = os.getenv("HOSTPINNACLE_PARTNER_ID")  # Partner/Account ID
        self.sender_id = os.getenv("HOSTPINNACLE_SENDER_ID")  # Default sender name

    def send_sms(self, recipients, message):
        """
        Send SMS via HostPinnacle.
        recipients: list of phone numbers (must be in format 2547XXXXXXXX)
        message: string
        """
        if not recipients:
            raise ValueError("No recipients provided")

        numbers = ",".join(recipients)

        payload = {
            "apikey": self.api_key,
            "partnerID": self.partner_id,
            "message": message,
            "shortcode": self.sender_id,
            "mobile": numbers,
        }

        try:
            response = requests.post(self.api_url, data=payload)
            response.raise_for_status()
            result = response.json()

            # ✅ HostPinnacle returns a dict with status info
            if str(result.get("responses", [{}])[0].get("status")) == "SUCCESS":
                print("✅ SMS sent successfully:", result)
            else:
                print("⚠️ SMS sending issue:", result)

            return result

        except Exception as e:
            print("❌ Error sending SMS:", str(e))
            raise
