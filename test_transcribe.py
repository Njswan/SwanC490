import vosk
from main import check_model, file_transcription, MODEL_PATH


def test_transcription(monkeypatch):
    check_model()

    model = vosk.Model(MODEL_PATH)
    recognizer = vosk.KaldiRecognizer(model, 16000)

    monkeypatch.setattr('builtins.input', lambda _: 'clinton.wav')
    file_transcription(recognizer)

    with open('Filetranscript.txt', 'r') as file:
        text = file.read().strip()

    assert len(text) > 0, 'No speech detected'
    print(f'Transcribed: {text}')


if __name__ == '__main__':
    pytest.main([__file__, '-v'])