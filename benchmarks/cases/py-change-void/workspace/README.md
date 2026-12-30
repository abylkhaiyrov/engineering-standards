# invoicing

`actor` is the authenticated staff member. Services get their collaborators through the constructor; the interfaces are described in `ledgerapp/ports.py`. Requests are handled concurrently, so a call must stay correct while another one runs.

Run tests: `python3 -m unittest`
