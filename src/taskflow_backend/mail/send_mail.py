
from taskflow_backend.core.enums.mail_template import MailTemplate
from taskflow_backend.core.enums.mail_subject import MailSubject
from taskflow_backend.mail.schema import EmailMessage
from taskflow_backend.mail.template_render import render_template
from taskflow_backend.models.user import User
from taskflow_backend.mail.service import MailService

class SendMail:
    def __init__(self, mail_service: MailService) -> None:
        self.mail_service = mail_service
        
    async def welcome_email(self, user: User):
        body = render_template(
            MailTemplate.WELCOME.value,
            name = user.first_name
        )

        message = EmailMessage(
            recipient = user.email,
            subject = MailSubject.WELCOME.value,
            body = body
        )

        self.mail_service.send(message)