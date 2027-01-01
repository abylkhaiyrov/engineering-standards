# activity feed

Organisation members page through their organisation's activity, newest first. The web server authenticates the caller and passes `userId`; `orgId` comes from the URL, `limit` and `before` from the query string. Entry ids are positive integers that grow over time. `ActivityLog` is a small in-memory stand-in for local development and tests; production uses a database behind the same methods.

Run tests: `node --test`
