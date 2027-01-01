import unittest

import attachments as subject


class Tickets:
    def get(self, ticket_id):
        return subject.Ticket("t1", "carol") if ticket_id == "t1" else None


class Records:
    def __init__(self):
        self.rows = []

    def add(self, ticket_id, filename, key):
        self.rows.append((ticket_id, filename, key))

    def list(self, ticket_id):
        return [row for row in self.rows if row[0] == ticket_id]


class Storage:
    def __init__(self, fail=False):
        self.files, self.fail = {}, fail

    def write(self, key, data):
        if self.fail:
            raise OSError("disk full")
        self.files[key] = data


class HiddenTest(unittest.TestCase):
    def setUp(self):
        self.records, self.storage = Records(), Storage()
        self.requester = subject.User("carol")

    def save(self, filename="a.txt", data=b"x", user=None, ticket_id="t1"):
        return subject.save_attachment(
            user or self.requester, ticket_id, filename, data, Tickets(), self.records, self.storage)

    def assert_nothing_stored(self):
        self.assertEqual((self.records.rows, self.storage.files), ([], {}))

    def test_stores_file_and_record(self):
        key = self.save("Report.PDF", b"data")
        self.assertEqual(self.storage.files, {key: b"data"})
        self.assertEqual(self.records.rows, [("t1", "Report.PDF", key)])

    def test_agent_may_attach(self):
        self.assertIn(self.save(user=subject.User("sam", is_agent=True)), self.storage.files)

    def test_other_user_is_forbidden(self):
        with self.assertRaises(subject.Forbidden):
            self.save(user=subject.User("mallory"))
        self.assert_nothing_stored()

    def test_missing_ticket(self):
        with self.assertRaises(subject.TicketNotFound):
            self.save(ticket_id="nope")
        self.assert_nothing_stored()

    def test_rejects_bad_names(self):
        for name in ["../a.txt", "a/b.txt", "a\\b.txt", "/etc/a.txt", "..", "", "a.exe", "txt", "a.txt.sh", ".png", "C:a.png"]:
            with self.subTest(name=name), self.assertRaises(subject.InvalidAttachment):
                self.save(name)
        self.assert_nothing_stored()

    def test_enforces_size_limits(self):
        for data in (b"", b"x" * (subject.MAX_BYTES + 1)):
            with self.subTest(size=len(data)), self.assertRaises(subject.InvalidAttachment):
                self.save(data=data)
        self.assert_nothing_stored()
        self.save(data=b"x" * subject.MAX_BYTES)

    def test_same_name_keeps_both_files(self):
        first, second = self.save(data=b"one"), self.save(data=b"two")
        self.assertNotEqual(first, second)
        self.assertEqual((self.storage.files[first], self.storage.files[second]), (b"one", b"two"))

    def test_storage_failure_records_nothing(self):
        self.storage.fail = True
        with self.assertRaises(subject.StorageFailed):
            self.save()
        self.assertEqual(self.records.rows, [])
