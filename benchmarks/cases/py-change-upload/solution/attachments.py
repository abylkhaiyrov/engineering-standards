import os
import unicodedata
import uuid
from dataclasses import dataclass

MAX_BYTES = 5 * 1024 * 1024
ALLOWED_EXTENSIONS = (".png", ".jpg", ".pdf", ".txt")


class AttachmentError(Exception):
    pass


class Forbidden(AttachmentError):
    pass


class TicketNotFound(AttachmentError):
    pass


class InvalidAttachment(AttachmentError):
    pass


class StorageFailed(AttachmentError):
    pass


@dataclass(frozen=True)
class User:
    id: str
    is_agent: bool = False


@dataclass(frozen=True)
class Ticket:
    id: str
    requester_id: str


def _visible_ticket(user, ticket_id, tickets) -> Ticket:
    ticket = tickets.get(ticket_id)
    if ticket is None:
        raise TicketNotFound(ticket_id)
    if not user.is_agent and ticket.requester_id != user.id:
        raise Forbidden(ticket_id)
    return ticket


def list_attachments(user, ticket_id, tickets, records):
    _visible_ticket(user, ticket_id, tickets)
    return records.list(ticket_id)


def save_attachment(user, ticket_id, filename, data, tickets, records, storage) -> str:
    ticket = _visible_ticket(user, ticket_id, tickets)
    if not isinstance(filename, str):
        raise InvalidAttachment("file name is not allowed")
    if "/" in filename or "\\" in filename or not filename.lower().endswith(ALLOWED_EXTENSIONS):
        raise InvalidAttachment("file name is not allowed")
    # A colon is a Windows drive or stream separator; ".png" is an extension without a name.
    if ":" in filename or not os.path.splitext(filename.strip())[1]:
        raise InvalidAttachment("file name is not allowed")
    if any(unicodedata.category(char) == "Cc" for char in filename):
        raise InvalidAttachment("file name is not allowed")
    if not 1 <= len(data) <= MAX_BYTES:
        raise InvalidAttachment("file size is not allowed")
    key = uuid.uuid4().hex + os.path.splitext(filename)[1].lower()
    try:
        storage.write(key, data)
    except OSError as error:
        raise StorageFailed(ticket.id) from error
    records.add(ticket.id, filename, key)
    return key
