from dataclasses import replace

from .models import Preferences


class PreferenceService:
    def __init__(self, store):
        self._store = store

    def get(self, user_id):
        return self._store.load(user_id) or Preferences()

    def update(self, user_id, changes):
        updated = replace(self.get(user_id), **changes)
        self._store.save(user_id, updated)
        return updated
