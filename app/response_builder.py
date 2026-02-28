from sqlalchemy.orm import Session
from . import crud


def build_response(db: Session, primary_id: int):
    contacts = crud.get_linked_contacts(db, primary_id)

    primary = None
    emails = []
    phones = []
    secondary_ids = []

    for c in contacts:
        if c.linkPrecedence == "primary":
            primary = c

    for c in contacts:
        if c.email and c.email not in emails:
            emails.append(c.email)
        if c.phoneNumber and c.phoneNumber not in phones:
            phones.append(c.phoneNumber)
        if c.linkPrecedence == "secondary":
            secondary_ids.append(c.id)

    if primary.email in emails:
        emails.remove(primary.email)
        emails.insert(0, primary.email)

    if primary.phoneNumber in phones:
        phones.remove(primary.phoneNumber)
        phones.insert(0, primary.phoneNumber)

    return {
        "contact": {
            "primaryContactId": primary.id,
            "emails": emails,
            "phoneNumbers": phones,
            "secondaryContactIds": secondary_ids
        }
    }