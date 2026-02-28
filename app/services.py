from sqlalchemy.orm import Session
from . import crud, models
from .response_builder import build_response


def identify_contact(db: Session, email=None, phone=None):

    try:
        existing = crud.get_contacts_by_email_or_phone(db, email, phone)

        if not existing:
            new_contact = crud.create_contact(db, email, phone)
            return build_response(db, new_contact.id)

        all_contacts = crud.get_all_related_contacts(db, existing)

        primary = min(all_contacts, key=lambda x: x.createdAt)
        primary_id = primary.id

        for contact in all_contacts:
            if contact.id != primary_id:
                contact.linkedId = primary_id
                contact.linkPrecedence = "secondary"

        db.commit()

        emails = {c.email for c in all_contacts if c.email}
        phones = {c.phoneNumber for c in all_contacts if c.phoneNumber}

        if (email and email not in emails) or (phone and phone not in phones):
            crud.create_contact(
                db,
                email=email,
                phone=phone,
                linked_id=primary_id,
                precedence="secondary"
            )

        return build_response(db, primary_id)

    except Exception as e:
        db.rollback()
        raise e