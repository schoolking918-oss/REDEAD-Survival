# Termux Bridge

This bridge connects the LocalAI Agent Android app to a llama.cpp server using Python's standard library (no pip packages required).

## Start it on the same Samsung phone
1. Start your model server in Termux:
   `llama-server -m ~/models/qwen.gguf -c 1024 -t 2 --host 127.0.0.1 --port 8080`
2. In a second Termux session, run:
   `python ~/LocalAI/bridge.py`
3. In the app, leave the bridge URL as `http://127.0.0.1:8000`.

Copy `bridge.py` from this folder to `~/LocalAI/bridge.py` first. The bridge listens on loopback only by default and does not run shell commands or modify files. It only forwards chat messages to llama.cpp.

## Endpoints
- `GET /health` reports bridge and model-server availability.
- `POST /chat` accepts `{"message":"..." }` and returns `{"response":"..." }`.

To change the model server address, set `LOCALAI_LLM_URL`. To change the bind address or port, set `LOCALAI_BRIDGE_HOST` and `LOCALAI_BRIDGE_PORT`. Keep the bind address at `127.0.0.1` unless you deliberately configure LAN access and add authentication/firewall protection.
