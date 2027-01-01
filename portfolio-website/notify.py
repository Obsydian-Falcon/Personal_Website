import logging

import httpx

from config import settings

logger = logging.getLogger(__name__)

def send_contact_notification(name: str, email: str, message: str) -> None:
    if settings.mailgun_sending_key is None or settings.notify_to is None:
        logger.warning("Mailgun not configured; skipping contact notification")
        return

    try:
        response = httpx.post(
            f"{settings.mailgun_api_base}/v3/{settings.mailgun_domain}/messages",
            auth=("api", settings.mailgun_sending_key.get_secret_value()),
            data={
                "from": f"Portfolio site <contact@{settings.mailgun_domain}>",
                "to": settings.notify_to,
                "subject": "New contact form message",
                "text": f"From: {name} <{email}>\n\n{message}",
                "h:Reply-To": email,
                "o:tracking": "no",
            },
            timeout=10,
        )
        response.raise_for_status()
    except httpx.HTTPError:
        logger.exception("Failed to send contact notification")
