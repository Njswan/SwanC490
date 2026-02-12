import pytest
from main import MODEL_PATH, check_model, file_transcription
import vosk


def test_file_transcription(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "clinton.wav")

    check_model()
    model = vosk.Model(MODEL_PATH)
    recognizer = vosk.KaldiRecognizer(model, 16000)

    file_transcription(recognizer)

    with open("Filetranscript.txt", "r") as f:
        content = f.read()

    captured = capsys.readouterr()
    print(f"\n\nTranscribed: {captured.out}\n")

    assert len(content.strip()) > 0, "No speech detected"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
