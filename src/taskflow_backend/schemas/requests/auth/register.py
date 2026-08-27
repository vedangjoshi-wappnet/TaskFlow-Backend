from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator
import re

class UserRegistrationRequest(BaseModel):
    first_name: str = Field(
        ...,                # ... means REQUIRED
        min_length = 2,
        max_length = 100,
        description = "First name of the user"
    )

    last_name: str = Field(
        ...,                # REQUIRED
        min_length = 2,
        max_length = 100,
        description = "Last name of the user"
    )

    email: EmailStr = Field(
        ...,
        description = "Email address of the user"
    )

    password: str = Field(
        ...,
        min_length = 8,
        max_length = 128,
        description = "Password must be 8-128 characters"
    )

    @field_validator('first_name')
    @classmethod
    def validate_first_name(cls, v: str) -> str:
        # Check if empty or only whitespace
        if not v or not v.strip():
            raise ValueError('First name is required')

        # Remove leading/trailing whitespace
        v = v.strip()

        # Check for length validations
        if len(v) < 2:
            raise ValueError('First name must be at least 2 characters long')
        
        if len(v) > 100:
            raise ValueError('First name must not exceed 100 characters')

        if not re.match(r"^[a-zA-Z\s\-']+$", v):
            raise ValueError('First name can only contain letters, spaces, hyphens, and apostrophes')

        if not v[0].isupper():
            raise ValueError('First name must start with an uppercase letter')
        
        # Check for multiple consecutive spaces
        if re.search(r'\s{2,}', v):
            raise ValueError('First name cannot contain multiple consecutive spaces')
        
        # Check for special characters at start or end
        if v[0] in ["-", "'"] or v[-1] in ["-", "'"]:
            raise ValueError('First name cannot start or end with a hyphen or apostrophe')
        
        # Convert to title case (capitalize first letter of each word)
        return v.title()

    @field_validator('last_name')
    @classmethod
    def validate_last_name(cls, v: str) -> str:
        # Check if empty or only whitespace
        if not v or not v.strip():
            raise ValueError('Last name is required')

        # Remove leading/trailing whitespace
        v = v.strip()

        # Check for length validations
        if len(v) < 2:
            raise ValueError('Last name must be at least 2 characters long')
        
        if len(v) > 100:
            raise ValueError('Last name must not exceed 100 characters')

        if not re.match(r"^[a-zA-Z\s\-']+$", v):
            raise ValueError('Last name can only contain letters, spaces, hyphens, and apostrophes')

        if not v[0].isupper():
            raise ValueError('Last name must start with an uppercase letter')
        
        # Check for multiple consecutive spaces
        if re.search(r'\s{2,}', v):
            raise ValueError('Last name cannot contain multiple consecutive spaces')
        
        # Check for special characters at start or end
        if v[0] in ["-", "'"] or v[-1] in ["-", "'"]:
            raise ValueError('Last name cannot start or end with a hyphen or apostrophe')
        
        # Convert to title case (capitalize first letter of each word)
        return v.title()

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

    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        # Check length
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long.')
        if len(v) > 128:
            raise ValueError('Password must not exceed 128 characters.')

        # Check for upper-case character
        if not re.search(r'[A-Z]', v):
            raise ValueError('Password must contain at least 1 uppercase character.')
        
        # Check for lower-case character
        if not re.search(r'[a-z]', v):
            raise ValueError('Password must contain at least 1 lowercase character.')

        # Check for numerical character
        if not re.search(r'\d', v):
            raise ValueError('Password must contain at least 1 numerical character.')

        # Check for special character
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', v):
            raise ValueError('Password must contain at least one special character (!@#$%^&*(),.?":{}|<>)')

        return v

    # Cross-field validation
    @model_validator(mode='after')
    def validate_all_fields(self) -> 'UserRegistrationRequest':
        # Check if first name and last name are the same
        if self.first_name.lower() == self.last_name.lower():
            raise ValueError('First name and last name cannot be the same')

        return self