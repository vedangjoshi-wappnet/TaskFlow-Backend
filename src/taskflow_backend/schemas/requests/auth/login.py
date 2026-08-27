from pydantic import BaseModel, Field, field_validator

class LoginRequest(BaseModel):
    email: str = Field(
        ...,
        description = "Registered email address of the user",
        example = "user@gmail.com"
    )

    password: str = Field(
        ...,
        description = "Password of the user",
        example = "uSER@123"
    )

    @field_validator('email')
    @classmethod
    def validate_email(cls, v: str) -> str:
        # Remove leading/trailing whitespace
        v = v.strip()
        
        # EmailStr already validates email format, but we add extra checks
        
        # Check for common disposable email domains (optional)
        disposable_domains = ['tempmail.com', 'throwaway.com', 'mailinator.com']
        domain = v.split('@')[-1].lower()
        if domain in disposable_domains:
            raise ValueError('Disposable email addresses are not allowed')
        
        # Check for common typos in domain
        common_typos = ['gmial.com', 'gmail.con', 'yaho.com']
        if domain in common_typos:
            raise ValueError(f'Did you mean {domain.replace("gmial", "gmail").replace("con", "com")}?')
        
        # Check for plus addressing (optional - block if not allowed)
        # if '+' in v.split('@')[0]:
        #     raise ValueError('Email addresses with plus addressing are not allowed')
        
        return v.lower()