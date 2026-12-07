# Mobile example

Two files that hold the decisions people get wrong on the first version of a feed and a sync layer. They type-check with `tsc --strict` against a small shim, so you can read them without installing React Native.

```bash
npx --yes -p typescript@5 tsc --noEmit --strict --jsx react-jsx --target es2020 --moduleResolution bundler --module esnext FeedList.tsx syncQueue.ts shims.d.ts
```

| File | The failure it prevents |
|---|---|
| `FeedList.tsx` | A `ScrollView` of rows that stutters at 50 items; images decoded at full resolution; rows re-rendering because the key changes |
| `syncQueue.ts` | Writes that wait for the network; a queue that silently drops mutations on failure; a conflict resolved by whoever wrote last |

## The three numbers in `FeedList.tsx`

- `getItemLayout` with a fixed `ROW_HEIGHT` means the list can jump to any offset without measuring, which is what makes fast scrolling smooth.
- `initialNumToRender`, `maxToRenderPerBatch` and `windowSize` are set explicitly, because the defaults are tuned for a demo, not a 500-row feed.
- Image URLs request the pixel width that will be drawn (`width * PixelRatio.get()`), so a 4000 px photo is not decoded for a 72 pt thumbnail.

## What `syncQueue.ts` refuses to do

It does not resolve a conflict by overwriting. It stops, keeps the mutation queued, and surfaces the server version, because the alternative is a user losing an edit they can see on screen.

## What this is not

- Not a runnable app. There is no React Native project, no bundler and no native module: the two files type-check against a shim so the patterns can be read in a minute.
- Not a state library recommendation. The queue is plain TypeScript on purpose; swap in your own store and keep the ordering and conflict rules.
- Not a conflict UI. It stops and surfaces the server version, which is the safe default; the screen that asks the user which edit wins is product work.
- Not persistence. `syncQueue.ts` keeps mutations in memory; a real queue is written to disk before the request, or a crash loses the edit it was protecting.
