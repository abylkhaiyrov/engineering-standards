# helpdesk attachments

A ticket is visible to the customer who opened it and to support agents. `user` is the authenticated caller. Other users must not read or change it.

`tickets.get(id)` returns a `Ticket` or `None`. `records.add(ticket_id, filename, key)` and `records.list(ticket_id)` keep the file list. `storage.write(key, data)` raises `OSError` on failure and overwrites an existing key.

Run tests: `python3 -m unittest`
