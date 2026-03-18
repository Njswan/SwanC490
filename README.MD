# C490TTS — Capstone Meeting Room Management System

A full-stack meeting room booking platform built for Bridgewater State University. Combines a Django REST API backend, a NiceGUI admin panel with a custom theme engine, a voice-controlled booking agent powered by LangChain + Ollama, and an HTTP booking client — all containerized with Docker and deployed via GitHub Actions CI/CD.

## Architecture

```
┌──────────────────────────────────────────────────────────┐
│                   Digital Ocean Droplet                   │
│                                                          │
│   ┌────────────────────┐   ┌──────────────────────────┐  │
│   │  Django REST API   │   │  NiceGUI Admin Panel     │  │
│   │  (Gunicorn :8000)  │   │  (Gooey.py :8081)        │  │
│   └────────────────────┘   └──────────────────────────┘  │
│              │                         │                  │
│              └──────── SQLite ─────────┘                  │
└──────────────────────────────────────────────────────────┘
         ▲                        ▲
         │                        │
   HttpClient.py             Agent0.py
   (REST client)         (Voice + LLM agent)
```

## Components

### Gooey.py — Admin Panel

A NiceGUI web interface for managing meeting rooms directly against the Django SQLite database. Supports adding/removing rooms, changing capacity, and viewing all rooms in a sortable table. Includes a custom theme engine (`customthemes.py`) with 7 themes — a Wizard fantasy theme plus 6 Linux distro themes (Arch, Debian, Ubuntu, Fedora, openSUSE, Gentoo) — each with dark and light variants. Theme and dark mode preferences persist across sessions via NiceGUI's `app.storage.user`.

### Agent0.py — Voice Booking Agent

A LangChain agent using Ollama (`llama3.2:3b`) for natural language room booking queries. Reads the voice transcription from `Filetranscript.txt` (written by `main.py`) and cross-references three data sources (local CSV, server bookings via `HttpClient.py`, available rooms) to answer questions about room availability and existing bookings. Responses are validated against a keyword list and prefixed with `Success` or `Failure`.

### HttpClient.py — REST API Client

Handles authentication and CRUD operations against the Django REST API: login, list available rooms, book rooms, view bookings, and cancel bookings. Successful bookings are also saved locally to `Mybookings.csv`. Configured via `.env` environment variables.

### main.py — Speech-to-Text

Offline speech recognition using Vosk. Supports live microphone input (writes to `Spoken_words.txt`) and WAV file transcription (writes to `Filetranscript.txt`). File transcription output feeds into the voice booking agent.

### dbmang.py — Database Module

Direct SQLite operations for the admin panel: add room, remove room (with cascading booking deletion logged to `cancelled_bookings.csv`), change capacity, and fetch room data.

## Requirements

- Python 3.12+
- Docker (optional, for containerized testing)
- PortAudio (for microphone input)
- Ollama with `llama3.2:3b` (for the voice agent)

## Installation

### Local Setup

```bash
pip install -r requirements.txt
```

Download the Vosk model:

```bash
wget https://alphacephei.com/vosk/models/vosk-model-en-us-0.22-lgraph.zip
unzip vosk-model-en-us-0.22-lgraph.zip
```

### Docker Setup

```bash
docker build -t vosk-tts .
docker run -it vosk-tts
```

## Configuration

Create a `.env` file with your API credentials:

```
SLOGIN=your_email
SPASS=your_password
SURLOGIN=http://your-api/api/v1/member/
SURLAVAILABLE=http://your-api/api/v1/meeting-rooms/available/
SURLBOOK=http://your-api/api/v1/meeting-rooms
SURLLIST=http://your-api/api/v1/meeting-rooms/my-bookings/
SURLCANCEL=http://your-api/api/v1/meeting-rooms
SWEBSITE=http://your-api-base-url
```

`SWEBSITE` is the base URL of the deployed server, used by the post-deploy smoke tests to verify the site is live.

## Usage

### Admin Panel

```bash
python Gooey.py
```

Launches on `http://localhost:8081`. Use the footer controls to switch between themes and toggle dark/light mode.

**Note:** The last line of `Gooey.py` is configured for deployment with `host='0.0.0.0'`. To run locally, change it to `host='127.0.0.1'`:

```python
ui.run(storage_secret='bsu-meeting-rooms', host='127.0.0.1', port=8081, title="BSU Meeting Rooms Admin Panel")
```

### Speech-to-Text

```bash
python main.py
```

Choose option 1 for live microphone input or option 2 for WAV file transcription.

### HTTP Client

```bash
python HttpClient.py
```

### Voice Agent

Requires Ollama running locally with the `llama3.2:3b` model pulled:

```bash
ollama pull llama3.2:3b
python Agent0.py
```

## Testing

```bash
pytest tests/testmodule.py -v -s
```

The test suite covers speech-to-text model loading, file transcription, HTTP client operations (login, booking, listing, cancellation), voice agent query execution, and database CRUD operations against a test SQLite database.

## Project Structure

```
├── Gooey.py                # NiceGUI admin panel
├── customthemes.py         # Theme engine (Wizard + 6 distro themes, dark/light)
├── dbmang.py               # SQLite database operations
├── Agent0.py               # LangChain + Ollama voice booking agent
├── HttpClient.py           # REST API client
├── main.py                 # Vosk speech-to-text
├── requirements.txt
├── Dockerfile
├── .env                    # Environment variables (not committed)
├── testdb.sqlite3          # Test database
├── Mybookings.csv          # Local bookings cache
├── clinton.wav             # Test audio file
├── voice.wav               # Test audio file
├── tests/
│   ├── testmodule.py       # Main pytest suite
│   ├── Networktest.py      # Post-deploy smoke tests (server 200, auth 401)
│   └── HTTPTESTR.py        # Experimental HTTP test sandbox
└── .github/
    └── workflows/
        └── Nicks_CI.yml    # CI/CD pipeline
```

## CI/CD

GitHub Actions pipeline (`Nicks_CI.yml`) triggers on push/PR to `master`:

1. **Build & Test** — Spins up an Ollama service container, pulls `llama3.2:3b`, builds the Docker image, runs flake8 linting across all modules, and executes the pytest suite with API secrets injected via environment variables.
2. **Deploy** — On push to `master`, SCPs `Gooey.py`, `customthemes.py`, and `dbmang.py` to the Digital Ocean droplet at `/opt/Room_booking_serve/`, runs `pip install` and `manage.py migrate`, then restarts the `roombooking` systemd service. Uses `SSH_PRIVATE_KEY`, `SSH_USER`, and `DROPLET_IP` secrets.
3. **Post-Deploy Test** — Runs `Networktest.py` against the live deployment using `SWEBSITE` to confirm the server returns 200 and `SURLLIST` to verify auth is enforced (expects 401).

## Audio File Format

For file transcription, use WAV format with 16000 Hz sample rate, mono channel, 16-bit PCM. Convert with ffmpeg:

```bash
ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav
```

## License

MIT