import base64
import json
import os
import urllib.request
from django.core.mail.backends.base import BaseEmailBackend


class BrevoHTTPEmailBackend(BaseEmailBackend):
    """
    Send Django emails over HTTPS using Brevo (Sendinblue) API v3.
    Works on Render Free Tier where outbound SMTP ports (587/465) are blocked.
    """

    API_URL = "https://api.brevo.com/v3/smtp/email"

    def send_messages(self, email_messages):
        api_key = os.environ.get("BREVO_API_KEY", "").strip()
        if not api_key or not email_messages:
            return 0

        sent_count = 0
        for msg in email_messages:
            try:
                from_email = msg.from_email or "ghidoratransport@gmail.com"
                sender_name = "Ghidora Transport"
                sender_addr = from_email
                if "<" in from_email and ">" in from_email:
                    sender_name = from_email.split("<", 1)[0].strip() or sender_name
                    sender_addr = from_email.split("<", 1)[1].split(">", 1)[0].strip()

                to_list = [{"email": addr} for addr in (msg.to or []) if addr]
                if not to_list:
                    continue

                payload = {
                    "sender": {"name": sender_name, "email": sender_addr},
                    "to": to_list,
                    "subject": msg.subject or "",
                    "textContent": msg.body or "",
                }

                # Support HTML alternative
                for alt_content, alt_mime in getattr(msg, "alternatives", []):
                    if alt_mime == "text/html" and alt_content:
                        payload["htmlContent"] = alt_content
                        break

                if getattr(msg, "content_subtype", "") == "html" and "htmlContent" not in payload:
                    payload["htmlContent"] = msg.body or ""

                # Support attachments (e.g. PDF receipts)
                attachments = []
                for att in getattr(msg, "attachments", []):
                    if isinstance(att, tuple) and len(att) >= 2:
                        filename, content = att[0], att[1]
                        if isinstance(content, str):
                            content = content.encode("utf-8")
                        attachments.append({
                            "name": filename,
                            "content": base64.b64encode(content).decode("ascii"),
                        })
                if attachments:
                    payload["attachment"] = attachments

                req = urllib.request.Request(
                    self.API_URL,
                    data=json.dumps(payload).encode("utf-8"),
                    headers={
                        "accept": "application/json",
                        "content-type": "application/json",
                        "api-key": api_key,
                    },
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=20) as resp:
                    if 200 <= resp.status < 300:
                        sent_count += 1
            except Exception as exc:
                if not self.fail_silently:
                    print(f"[BrevoHTTPEmailBackend] Error sending email: {exc}")
        return sent_count
