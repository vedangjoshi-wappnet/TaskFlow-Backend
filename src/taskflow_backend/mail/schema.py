from dataclasses import dataclass

@dataclass
class EmailMessage:
    recipient: str
    subject: str
    body: str
    is_html: bool = True