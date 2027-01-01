# orders

An order is visible to the customer who placed it and to admins. `actor` is the authenticated user. Requests are handled concurrently, so a call must stay correct while another one runs.

Compile: `javac -d out *.java`
