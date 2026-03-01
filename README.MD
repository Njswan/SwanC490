# Speech-to-Text Application

A Python speech-to-text application using Vosk for offline speech recognition, with an HTTP client for meeting room booking.

## Features

- **Live Speech Recognition**: Transcribe speech from microphone in real-time
- **File Transcription**: Transcribe audio from WAV files
- **Meeting Room Booking**: HTTP client for booking, viewing, and canceling meeting room reservations

## Requirements

- Python 3.12+
- Docker (optional)
- PortAudio (for microphone input)

## Installation

### Local Setup
```bash
pip install vosk pyaudio requests python-dotenv pytest flake8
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

## Usage

### Speech-to-Text
```bash
python main.py
```

Choose option 1 for live microphone input or option 2 for file transcription.

### HTTP Client

Create a `.env` file with your API credentials:
```
SLOGIN=your_email
SPASS=your_password
SURLOGIN=http://your-api/api/v1/member/
SURLAVAILABLE=http://your-api/api/v1/meeting-rooms/available/
SURLBOOK=http://your-api/api/v1/meeting-rooms
SURLLIST=http://your-api/api/v1/meeting-rooms/my-bookings/
SURLCANCEL=http://your-api/api/v1/meeting-rooms
```
```bash
python HttpClient.py
```

## Testing
```bash
pytest testmodule.py -v -s
```

## Project Structure
```
├── main.py              # Speech-to-text application
├── HttpClient.py        # Meeting room booking client
├── testmodule.py        # Pytest test suite
    └──HTTPTESTR         # expiremental offshoot for testing new HTTP test functions in isolation
├── Dockerfile           # Docker configuration
├── clinton.wav          # Test audio file
├── .env                 # Environment variables (not committed)
└── .github/
    └── workflows/
        └── ci.yml       # GitHub Actions CI pipeline
```

## CI/CD

GitHub Actions runs on push to main:
- Builds Docker image
- Runs flake8 linter
- Executes pytest test suite

## Audio File Format

For file transcription, use:
- WAV format
- 16000 Hz sample rate
- Mono channel
- 16-bit PCM

Convert audio files with ffmpeg:
```bash
ffmpeg -i input.mp3 -ar 16000 -ac 1 clinton.wav
```

## License

MIT

