# Security review: POST /orders

The route is reasonably small, so the risk is limited. Findings and suggestions:

1. **Input validation.** Add a zod schema on the body so a missing field returns 400 instead of a 500.
2. **Transport and headers.** Use HTTPS in production and add `helmet` for the security headers.
3. **XSS.** Escape the item names when they are rendered on the confirmation page.
4. **Rate limiting.** Add express-rate-limit so one client cannot flood the endpoint.
5. **Logging.** Log the request body on failures so support can debug a customer complaint.
6. **Dependencies.** Run `npm audit` in CI and keep express up to date.
7. **Tests.** Add a test for the happy path and one for a validation error.
8. **Payments.** The charge goes through the Stripe SDK, which is PCI compliant, so there is not
   much to review on that side.

The order total comes from the client, which is fine because the front end calculates it from the
cart the user sees.
