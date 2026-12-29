import csv
import io
from dataclasses import dataclass
from typing import List

COLUMNS = ["name", "email"]
MAX_CONTACTS = 1000


class ImportFailed(ValueError):
    pass


@dataclass(frozen=True)
class Contact:
    name: str
    email: str


def parse_contacts(data: bytes) -> List[Contact]:
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise ImportFailed("file is not UTF-8") from error
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    contacts: List[Contact] = []
    try:
        if next(reader, None) != COLUMNS:
            raise ImportFailed("header must be name,email")
        for row in reader:
            contacts.append(_contact(row, reader.line_num))
            if len(contacts) > MAX_CONTACTS:
                raise ImportFailed(f"more than {MAX_CONTACTS} contacts")
    except csv.Error as error:
        raise ImportFailed(f"line {reader.line_num}: malformed CSV") from error
    return contacts


def _contact(row: List[str], line: int) -> Contact:
    if len(row) != len(COLUMNS):
        raise ImportFailed(f"line {line}: expected {len(COLUMNS)} columns")
    name, email = (value.strip() for value in row)
    local, separator, domain = email.partition("@")
    if not name or not local or not separator or "." not in domain:
        raise ImportFailed(f"line {line}: name and a valid email are required")
    return Contact(name, email)
