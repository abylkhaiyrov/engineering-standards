import tempfile
import unittest

from settings.api import patch_preferences
from settings.files import PreferenceFiles
from settings.service import PreferenceService


class SettingsTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.service = PreferenceService(PreferenceFiles(folder.name))

    def test_update_keeps_other_fields(self):
        patch_preferences(7, {"language": "de"}, self.service)
        result = patch_preferences(7, {"email_digest": False}, self.service)
        self.assertEqual((result["language"], result["email_digest"]), ("de", False))
