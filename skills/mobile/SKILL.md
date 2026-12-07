---
name: mobile
description: >-
  Expert guidance for building mobile apps: choosing native, React Native, Flutter or a PWA, then
  screen architecture, lists and images that stay at 60 fps, offline sync, push and deep links, store
  release and staged rollout, crash and startup budgets, and mobile-specific accessibility. Use when
  building, reviewing, shipping or debugging an iOS or Android app.
  Do NOT use for web-only responsive work (web-design), backend service design (backend), or store marketing copy and ASO content (content-creation).
license: MIT
version: 0.1.0
last_verified: 2026-12-05
depends_on: [web-design]
---

# Mobile engineering

Mobile is a constrained runtime with an approval gate in front of every release. Design for the constraint, and treat the store as a deploy step you cannot undo.

## Workflow

1. **Pick the stack from the requirement, not the fashion** (table below). Write the choice and the reason down; it is the most expensive decision to reverse.
2. **Budget before building:** cold start, app size, memory, battery, and the worst device you support. Set numbers, then measure on a real low-end device, not a simulator.
3. **Design the data layer for offline first** (`references/offline-and-sync.md`): local store, sync rules, conflict policy, retry, and what the user sees when the network is gone.
4. **Build screens from the platform's own patterns** (`references/react-native-patterns.md` for lists, images, state, animation, deep links and OTA): navigation stack, back behaviour, safe areas, keyboard avoidance, permission prompts at the moment of need.
5. **Instrument before release:** crash-free sessions, startup time, slow frames, network failure rate, and a way to kill a bad release (staged rollout, feature flag, or server-side switch).
6. **Ship small and watch** (`references/release-and-quality.md`): staged rollout, crash alerts, rollback plan.

## Stack decision

| Situation | Choose | Why |
|---|---|---|
| Heavy platform APIs, camera, Bluetooth, widgets, watch, deep OS integration | Native (Swift/Kotlin) | Every bridge is a tax, and you will hit an API the cross-platform layer does not expose |
| One team, mostly CRUD plus lists and forms, iOS and Android both needed | React Native (Expo) | Shared TypeScript, OTA updates, native modules when you need them |
| Heavy custom UI and animation, one design language across platforms | Flutter | Own rendering pipeline makes pixel parity cheap |
| Content, commerce, dashboards, no offline requirement | PWA / responsive web | No store gate, instant updates, one codebase; check what you lose (push on iOS, background work, install friction) |
| A game or 3D | Engine (Unity, Godot) | Not an app-framework problem |

Defaults that hold: Expo for React Native unless a native module forces bare; Hermes engine; TypeScript strict; one navigation library; no state library until two screens genuinely share mutable state.

## Principles that hold on every stack

- **Measure on device.** A simulator hides the CPU and memory ceiling your users live under.
- **Lists are the performance story.** Virtualize, key by stable id, keep row render pure, avoid measuring layout during scroll.
- **Images are the size story.** Request the size you render, cache to disk, decode off the main thread.
- **The network is optional.** Every screen needs an empty, loading, error and offline state, and a retry that actually retries.
- **Permissions are a UX flow.** Ask at the moment of need, explain first, and handle the permanent denial with a link to settings.
- **Never block the first frame.** Defer analytics, fonts and remote config until after the first screen is interactive.

## Wrong defaults, and when they are right

| Default | Why it is wrong | When it is right |
|---|---|---|
| Cross-platform for everything | Every native API you need becomes a bridge or a rewrite | Mostly CRUD, one team, both platforms, no deep OS integration |
| `ScrollView` for a long list | Renders every row, so 50 items stutter | Under about 10 static rows, or a form |
| Fetch on mount, no cache | Every screen re-fetches on navigation and the app feels slow | A screen that must always show live data and has one instance |
| Optimistic write, then reconcile later | A failed sync leaves the user looking at data that never saved | You surface the pending state and reconcile explicitly |
| Ask for permissions at launch | Users deny on principle before they see the value | A permission the app cannot function without, explained first |
| Ship to 100% on release day | You cannot stop a bad build, and crashes arrive all at once | A staged rollout is impossible on the platform, which is rare |

## Anti-patterns to flag in review## Anti-patterns to flag in review

- A release that cannot be turned off server-side or rolled back.
- Deep links, push payloads or OTA updates that are untested on a device that has the app already installed.
- Sync logic with no conflict policy, or a queue that drops items on failure.
- A permission requested at app launch with no explanation.
- Screens that assume a stable network, a logged-in user, or a full battery.
- Secrets in the bundle. Anything shipped to a device is public, including API keys, certificate pins you meant to rotate, and feature flags.

## Done means

- Cold start and frame timings recorded on the slowest supported device, with numbers, not impressions.
- Crash-free sessions and ANR rate visible in a dashboard, with an alert that reaches a human.
- Offline, slow network and permission-denied paths exercised on a real device.
- Release checklist run: version bumped, privacy manifest and permissions declared, store metadata updated, staged rollout configured, rollback path named.
