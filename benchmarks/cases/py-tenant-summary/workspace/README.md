# billing reports

Read-only reports over invoices. Every request carries a `Context` for the signed-in user. Companies (`tenant_id`) share one deployment and each company must only ever see its own figures. Summaries are cached for a minute because the underlying query is slow.

Run tests: `python3 -m unittest`
