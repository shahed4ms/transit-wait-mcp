# Transit Wait MCP

A Python Model Context Protocol server that lets a client discover and call
a tool to find the next transit departure and calculate the wait.

## Run locally

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python smoke_test.py
```

The test launches the server as a subprocess, initializes an MCP session,
discovers the tool, calls it, and checks its structured responses. To use
another MCP client, configure its stdio command as the absolute path to
`.venv/bin/python` and its single argument as the absolute path to `server.py`.

## Sample call

Call `next_departure` with `{"route":"M1","at":"07:15"}` to get
`{"route":"M1","departure":"07:40","wait_minutes":25}`. A departure at the
requested time has a wait of zero. After the last trip, both fields are null.
Invalid routes and times return tool errors.

The timetable is synthetic and covers two routes on a single service day.
There is no live feed, overnight rollover, or delay tracking.

**Resume bullet:** Built a Python MCP server exposing structured timetable
lookups and verified tool discovery, calls, and validation over stdio.
