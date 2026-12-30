# teams

A team has one owner, some admins and its members (the owner and admins are members). `actor` is the authenticated user. The global `User.admin` flag is for platform support. Requests are handled concurrently, so a call must stay correct while another one runs.

Compile: `javac -d out *.java`
