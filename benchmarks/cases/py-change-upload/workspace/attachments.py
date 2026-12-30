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
