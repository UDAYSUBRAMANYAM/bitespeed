from pydantic import BaseModel, EmailStr, model_validator
from typing import Optional, List


class IdentifyRequest(BaseModel):
    email: Optional[EmailStr] = None
    phoneNumber: Optional[str] = None

    @model_validator(mode="after")
    def validate_input(cls, values):
        if not values.email and not values.phoneNumber:
            raise ValueError("Provide at least email or phoneNumber")
        return values


class ContactResponse(BaseModel):
    primaryContactId: int
    emails: List[str]
    phoneNumbers: List[str]
    secondaryContactIds: List[int]


class IdentifyResponse(BaseModel):
    contact: ContactResponse