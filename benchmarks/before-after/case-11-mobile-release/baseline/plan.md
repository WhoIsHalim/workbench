# Release plan: v2

1. Submit to the App Store and Play Store on the same day, then release to 100% as soon as both are
   approved. The team is small and the build has been tested.
2. Ask for notification and location permissions at first launch, in one screen, so the prompts are
   done before the user reaches the catalogue.
3. Push fixes over the air with CodePush. That covers the JS changes, and the payment screen changes
   are JS as well, so a broken checkout can be fixed without a store review.
4. Crash reporting: the team reads the App Store reviews and the support inbox in the first week.
5. Offline: show a spinner and a retry button when a request fails.
6. Keep the API key in the app config so the client can call the pricing service directly.
7. Rollback: if something is badly wrong, submit a fixed build and wait for review.
