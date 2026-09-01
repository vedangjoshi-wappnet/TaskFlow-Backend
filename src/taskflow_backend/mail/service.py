import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from taskflow_backend.core.config import settings
from taskflow_backend.mail.schema import EmailMessage

class MailService:

    def send(self, message: EmailMessage) -> None:

        email = MIMEMultipart("alternative")

        email["From"] = (
            f"{settings.mail_from_name} "
            f"<{settings.mail_from}>"
        )

        email["To"] = message.recipient
        email["Subject"] = message.subject

        content_type = "html" if message.is_html else "plain"

        email.attach(
            MIMEText(
                message.body,
                content_type,
                "utf-8"
            )
        )

        with smtplib.SMTP(
            settings.mail_host,
            settings.mail_port
        ) as smtp:

            if settings.mail_use_tls:
                smtp.starttls()

            smtp.login(
                settings.mail_username,
                settings.mail_password
            )

            smtp.send_message(email)