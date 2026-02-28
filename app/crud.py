from sqlalchemy.orm import Session
from . import models


def create_contact(db: Session, email=None, phone=None, linked_id=None, precedence="primary"):
    contact = models.Contact(
        email=email,
        phoneNumber=phone,
        linkedId=linked_id,
        linkPrecedence=precedence
    )
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact


def get_contacts_by_email_or_phone(db: Session, email=None, phone=None):
    query = db.query(models.Contact)

    if email and phone:
        return query.filter(
            (models.Contact.email == email) |
            (models.Contact.phoneNumber == phone)
        ).all()

    if email:
        return query.filter(models.Contact.email == email).all()

    if phone:
        return query.filter(models.Contact.phoneNumber == phone).all()

    return []


def get_all_related_contacts(db: Session, initial_contacts):
    visited = set()
    queue = list(initial_contacts)

    result = []

    while queue:
        contact = queue.pop()

        if contact.id in visited:
            continue

        visited.add(contact.id)
        result.append(contact)

        # find all linked
        linked = db.query(models.Contact).filter(
            (models.Contact.email == contact.email) |
            (models.Contact.phoneNumber == contact.phoneNumber) |
            (models.Contact.linkedId == contact.id)
        ).all()

        queue.extend(linked)

    return result

def get_linked_contacts(db: Session, primary_id: int):
    return db.query(models.Contact).filter(
        (models.Contact.id == primary_id) |
        (models.Contact.linkedId == primary_id)
    ).all()