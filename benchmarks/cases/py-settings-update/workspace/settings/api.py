LANGUAGES = ("en", "de", "ru")


class BadRequest(Exception):
    pass


def _hour(value):
    return type(value) is int and 0 <= value <= 23


_FIELDS = {
    "language": lambda value: value in LANGUAGES,
    "email_digest": lambda value: type(value) is bool,
    "mentions_only": lambda value: type(value) is bool,
    "quiet_hours_start": _hour,
    "quiet_hours_end": _hour,
}


def patch_preferences(user_id, body, service):
    if not isinstance(body, dict) or not body:
        raise BadRequest("expected an object with at least one field")
    for name, value in body.items():
        if name not in _FIELDS or not _FIELDS[name](value):
            raise BadRequest(f"invalid field: {name}")
    return service.update(user_id, body).to_dict()
