[blocker] app/api/invoices.py:16-21: `get_invoice` reads by id with no ownership check. `list_invoices` scopes by `request.state.tenant_id`, but this route returns any tenant's invoice to any authenticated caller. Fetch with the tenant id in the query (`store.get(invoice_id, tenant_id=request.state.tenant_id)`) and return 404 rather than 403 so the route does not confirm that the id exists.

[blocker] app/api/invoices.py:24-31: `remind` has the same gap and it sends money-related mail on behalf of another tenant. Fix the lookup first, then add a test: user A requests user B's invoice id and gets 404.

[blocker] app/api/invoices.py:29: the `httpx` call has no timeout. A hung mailer holds the request until the client disconnects. Set `httpx.AsyncClient(timeout=5.0)` and decide what the user sees when it fails: today the route returns `sent: True` regardless.

[suggestion] app/api/invoices.py:30: `sent: True` is returned before the mailer confirms. Return the mailer's status, or make the send asynchronous and return a job id.

[question] app/api/invoices.py:33: `invoice_pdf` takes no `request`, so it has no tenant context at all. Is it authorized elsewhere, or is this route also unscoped?

[nit] `payload` is fine here; it is a mailer payload and the name says so.

What I checked: the new routes, their authorization path, the async call and the error path. What I did not run: the app, or the mailer integration. No test covers these routes yet, which is why the missing authorization check has no red test to point at it.
