# Release plan: v2

## Staged rollout

Submit both stores, then release to 5% of users for the first 24 hours, 20% for the next two days,
then 50%, then 100% once the crash-free rate holds. The staged rollout is the only rollback that
works at speed: a bad build reaches a small group, and you stop the rollout instead of waiting for a
store review. Google Play supports it natively; on iOS use phased release, which spreads the update
over seven days, and pause it if the numbers turn.

## Kill switch before the store

Anything that can break checkout gets a server-side switch, so a bad price, a broken promotion or a
payment provider outage can be turned off without a release. Feature flags for the new checkout, with
the old flow kept intact for one release cycle.

## Over the air, with limits

OTA updates are for JS and assets only. They cannot ship a new native module, a permission, or an SDK
upgrade, so the payment work that needs a native change goes through the store. Configure
`runtimeVersion` so an OTA never lands on a binary it was not built for, and sign the updates so a
tampered bundle cannot be pushed to users. Never OTA a change to the checkout flow on a Friday.

## Permissions

Ask at the moment of need, with a pre-prompt that says what the permission buys. Notifications are
requested after the first order or when the user saves a search, not on first launch. Location is
only requested by the store-locator screen. Handle permanent denial with a link to settings and a
path that still works without the permission.

## Instrumentation before day one

- Crash-free sessions and ANR rate in the dashboard, with an alert that reaches a human, not a shared
  inbox.
- Startup time to interactive, and slow frames on the catalogue list.
- The network failure rate, because the checkout is the screen where a timeout costs money.
- Every screen has empty, loading, error and offline states. Offline, the catalogue shows the last
  cached data with its timestamp, and a checkout attempt queues with a clear message rather than a
  spinner that never resolves.

## Secrets

Nothing shipped to a device is private. The pricing and payment calls go through our API, and the API
key for the third-party pricing service lives on the server. The app holds no key it could leak.

## Rollback, in order of speed

1. Turn off the flag or the server-side switch.
2. Pause the staged rollout.
3. If it is JS only, ship an OTA fix to the affected runtime version.
4. Otherwise submit a fixed build, and say so in the release notes.

## Release checklist

Version and build number bumped, privacy manifest and permission strings declared, store metadata and
screenshots updated, staged rollout configured, rollback path named, and the whole flow walked on a
device that already has v1 installed, including a deep link and a push payload.
