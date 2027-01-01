import json
import logging
import os
import tempfile
from pathlib import Path

from .models import Preferences

log = logging.getLogger(__name__)


class PreferenceFiles:
    def __init__(self, root):
        self._root = Path(root)

    def _path(self, user_id):
        return self._root / f"{int(user_id)}.json"

    def load(self, user_id):
        try:
            data = json.loads(self._path(user_id).read_text(encoding="utf-8"))
            return Preferences(**data)
        except Exception:
            log.debug("no preferences for user %s", user_id)
            return None

    def save(self, user_id, preferences):
        handle, temporary = tempfile.mkstemp(dir=self._root, suffix=".tmp")
        try:
            with os.fdopen(handle, "w", encoding="utf-8") as stream:
                json.dump(preferences.to_dict(), stream)
            os.replace(temporary, self._path(user_id))
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
