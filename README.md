# urirun-connector-youtube

Concrete `youtube://` URI Process API used by POA orchestrators and digital twins.

The connector—not the twin—owns operations:

- `youtube://host/channel-draft/command/prepare` prepares a deterministic launch pack without external effects;
- `youtube://host/environment/query/status` exposes safe binding state;
- metadata, transcript and highlight queries inspect public videos through `yt-dlp`;
- upload is intentionally absent, so any upload intent fails closed.

The draft and status processes select their context from explicit payload bindings or
`YOUTUBE_ACCOUNT_ID`, `YOUTUBE_CHANNEL_ID` and `YOUTUBE_ENVIRONMENT`. Responses contain
only presence, source and SHA-256 fingerprints for account/channel identifiers. They never
enumerate the process environment or return raw binding values.

```sh
urirun-connector-youtube manifest
urirun-connector-youtube report
urirun-connector-youtube prepare
pytest -q
```

Part of the ifURI solution · Apache-2.0
