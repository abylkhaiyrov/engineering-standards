from dataclasses import asdict, dataclass


@dataclass
class Preferences:
    language: str = "en"
    email_digest: bool = True
    mentions_only: bool = False
    quiet_hours_start: int = 22
    quiet_hours_end: int = 7

    def to_dict(self):
        return asdict(self)
