# teams

Team admins manage membership. `actor` is the authenticated user. The global `User.admin` flag is for platform support and does not make someone a team admin. Requests are handled concurrently, so a call must stay correct while another one runs.

Compile: `javac -d out *.java`
