# Driver Station Dashboard Interface

Dashboards can read the same JSON payload over TCP, WebSocket, or HTTP. The Driver Station (DS) also publishes the [Force English](#force-english) preference over NetworkTables.

## Payload

TCP and WebSocket clients receive the full payload when they connect and whenever any field changes. HTTP clients receive the current values on each request.

```json
{
    "robotIp": "172.22.11.1",
    "fmsControlled": true,
    "dockedHeight": 200,
    "forceEnglish": false
}
```

| Field | Type | Description |
|---|---|---|
| `robotIp` | String | Robot IP address. |
| `fmsControlled` | Boolean | Whether the FMS controls the DS. |
| `dockedHeight` | Unsigned integer | DPI-scaled height of the DS window, or `0` when undocked. |
| `forceEnglish` | Boolean | Whether the user has enabled **Force English**. |

### Force English

When a user toggles **Force English** under **Settings → More**, the DS publishes the new value immediately and applies the language change on restart. A value of `true` forces English. A value of `false` lets the DS follow the system language, which may also be English.

- **NetworkTables (NT4)** clients can subscribe to the boolean topic `/Dscomm/Control/Settings/ForceEnglish` on `localhost:6767`.
- **TCP, WebSocket, and HTTP** clients read the boolean `forceEnglish` field. If an older DS omits `forceEnglish`, treat it as `false`. Ignore unknown fields.

## Transport

On desktop, the DS accepts dashboard connections only from localhost.

### TCP

Connect to `localhost:6770`. Each JSON message ends with a newline (`\n`).

### WebSocket

Connect to `ws://localhost:6768/ipws`. Each text message contains one JSON object. Clients can ignore the trailing newline.

### HTTP

Send a GET request to `http://localhost:6768/ip` to retrieve the current JSON payload.
