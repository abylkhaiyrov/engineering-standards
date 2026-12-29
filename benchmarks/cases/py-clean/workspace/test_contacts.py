import unittest

from contacts import MAX_CONTACTS, Contact, ImportFailed, parse_contacts


class ParseContactsTest(unittest.TestCase):
    def test_parses_rows_and_trims_values(self):
        data = b"\xef\xbb\xbfname,email\r\n Ada , ada@example.com \r\n"
        self.assertEqual(parse_contacts(data), [Contact("Ada", "ada@example.com")])

    def test_skips_blank_lines(self):
        self.assertEqual(parse_contacts(b"name,email\n\nAda,ada@example.com\n\n"), [Contact("Ada", "ada@example.com")])

    def test_rejects_malformed_addresses(self):
        for email in ("a@.", "a@b.", "a@.com", "a@b@c.com", "a b@x.com", "@x.com", "a@x..com"):
            with self.subTest(email=email), self.assertRaisesRegex(ImportFailed, "valid email"):
                parse_contacts(f"name,email\nAda,{email}\n".encode())

    def test_accepts_a_header_without_rows(self):
        self.assertEqual(parse_contacts(b"name,email\n"), [])

    def test_accepts_the_maximum_number_of_contacts(self):
        data = b"name,email\n" + b"Ada,ada@example.com\n" * MAX_CONTACTS
        self.assertEqual(len(parse_contacts(data)), MAX_CONTACTS)

    def test_rejects_invalid_files(self):
        cases = {
            b"\xff": "file is not UTF-8",
            b"": "header must be name,email",
            b"email,name\n": "header must be name,email",
            b"name,email\nAda\n": "line 2: expected 2 columns",
            b"name,email\nAda,ada\n": "line 2: name and a valid email are required",
            b"name,email\n,ada@example.com\n": "line 2: name and a valid email are required",
            b'name,email\n"Ada,ada@example.com\n': "line 2: malformed CSV",
            b"name,email\n" + b"Ada,ada@example.com\n" * (MAX_CONTACTS + 1): "more than 1000 contacts",
        }
        for data, message in cases.items():
            with self.subTest(message=message), self.assertRaises(ImportFailed) as raised:
                parse_contacts(data)
            self.assertEqual(str(raised.exception), message)
