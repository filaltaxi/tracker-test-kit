# tracker-test-kit

A pytest test framework for a simulated 4G vehicle tracker.
Work in progress.

## Fake tracker protocol

Made-up text protocol used by the simulated tracker. One command per line.

| Command | Reply |
|---|---|
| `GET VERSION` | `VERSION 1.0.0` |
| `GET INTERVAL` | `INTERVAL <seconds>` (current value) |
| `SET INTERVAL <n>` | `OK`; interval stored |
| `SET INTERVAL abc` | `ERROR BAD VALUE` |
| `SET INTERVAL` (no value) | `ERROR BAD VALUE` |
| `SET INTERVAL <n>` outside 10–3600 | `ERROR OUT OF RANGE`; interval unchanged |
| anything else, including empty | `ERROR UNKNOWN COMMAND` |

Leading and trailing spaces are ignored. Replies end with `\r\n`.