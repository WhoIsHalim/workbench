# Security review: POST /orders

Two blockers, three should-fix, one note.

## Blocker: the order is not scoped to the caller

The handler loads the cart by id and charges it, so any authenticated user who guesses a cart id
spends someone else's cart. Scope every query to the caller in the query itself:

```js
const cart = await db.cart.findFirst({ where: { id, account_id: req.session.account_id } });
if (!cart) return res.status(404).end();
```

Not an `if` after the fetch: one forgotten branch is the whole vulnerability. Test it as user A
requesting user B's cart id and expect 404, and as user B on their own cart and expect 200.

## Blocker: the amount comes from the client

`total` in the body is trusted and charged. Compute the amount on the server from the stored cart
lines and the price table, then ignore any client-supplied total. Money that arrives from a request
body is an invitation.

## Should fix: the sort parameter is interpolated into SQL

`ORDER BY ${req.query.sort}` cannot be parameterized. Use an allowlist and map the key:

```js
const SORTS = { created: "created_at", total: "total_cents" };
const orderBy = SORTS[req.query.sort] ?? "created_at";
```

The same rule applies to filter fields and to any dynamic column in the reporting queries.

## Should fix: the charge is not idempotent

A retried request or a double click charges twice. Accept an `Idempotency-Key` header, store it with
the result, and return the stored result on replay. Add a unique constraint on
`(account_id, idempotency_key)` so the database catches what the application forgets.

## Should fix: session cookie and rotation

Set the session cookie `HttpOnly`, `Secure`, `SameSite=Lax`, with a `__Host-` prefix where the
domain allows it, and rotate the session id at login and at any privilege change. The current code
sets no flags, so the cookie is readable from JavaScript and travels over plain HTTP.

## Note: logs and error messages

Do not log the request body: it carries the card token and the customer's address. Log the order id,
the account id, and a correlation id, and redact the payment fields at the logger. Return one error
shape for authorization failures so the response does not reveal whether an order exists.

## Abuse tests to add

1. User A requests user B's cart: expect 404, not 200 and not 403 with detail.
2. A body with a `total` of 1 for a 200 cart: expect the charge to be 200.
3. The same `Idempotency-Key` twice: expect one charge and the same response.
4. A `sort` value of `1; drop table orders`: expect the default order, no error text.
5. A request with no session cookie: expect 401 before any database read.
