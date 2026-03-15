# Communication Patterns in Python

An educational project demonstrating three real-time communication patterns between a client and a server, using Python with FastAPI.

Each pattern lives in its own directory with a `server.py` and a `client.py`.

---

## Patterns covered

### 1. HTTP Streaming (`stream_http/`)

The server sends a response body in chunks over a regular HTTP connection. The client reads the chunks as they arrive without waiting for the full response.

- **Use case:** Delivering large or progressively generated content (e.g., file downloads, AI-generated text).
- **Protocol:** Plain HTTP with `StreamingResponse`.

### 2. Server-Sent Events (`sse/`)

The server pushes a continuous stream of events to the client over a long-lived HTTP connection. The client listens passively — only the server sends data.

- **Use case:** Live feeds, notifications, dashboards (one-way server → client).
- **Protocol:** HTTP with `text/event-stream` content type.

### 3. WebSocket (`web_socket/`)

A persistent, full-duplex connection where both the client and server can send messages at any time.

- **Use case:** Chat applications, collaborative tools, real-time games (two-way communication).
- **Protocol:** WebSocket (`ws://`).

---

## Setup

This project uses [uv](https://docs.astral.sh/uv/) for dependency management.

```bash
uv sync
```

---

## Running each example

Each pattern is independent. Open two terminals for each one — one for the server and one for the client.

### HTTP Streaming

```bash
# Terminal 1 — start the server on port 8001
uv run uvicorn stream_http.server:app --port 8001

# Terminal 2 — run the client
uv run python stream_http/client.py
```

### Server-Sent Events

```bash
# Terminal 1 — start the server on port 8001
uv run uvicorn sse.server:app --port 8001

# Terminal 2 — run the client
uv run python sse/client.py
```

### WebSocket

```bash
# Terminal 1 — start the server on port 8002
uv run uvicorn web_socket.server:app --port 8002

# Terminal 2 — run the client
uv run python web_socket/client.py
```

> Note: run only one server at a time on port 8001 (HTTP Streaming and SSE share the same default port in their clients).
