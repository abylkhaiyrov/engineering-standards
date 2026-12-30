# documents API

Organisations keep private documents. The web server authenticates the caller and passes `userId`; `orgId` and `documentId` come from the URL (`/orgs/:orgId/documents/:documentId`). Members may read and edit the documents of their own organisation and nothing else.

Run tests: `node --test`
