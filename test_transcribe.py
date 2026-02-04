import wave
import json
import vosk


MODEL_PATH = 'vosk-model-en-us-0.22-lgraph'


def test_transcription():
    model = vosk.Model(MODEL_PATH)
    recognizer = vosk.KaldiRecognizer(model, 16000)


    wf = wave.open('clinton.wav', 'rb')


    result_text = ''
    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            result_text += result.get('text', '') + ' '


    final = json.loads(recognizer.FinalResult())
    result_text += final.get('text', '')

    wf.close()


    assert len(result_text.strip()) > 0, 'No speech detected'
    print(f'Transcribed: {result_text}')


if __name__ == '__main__':
    test_transcription()
    print('Test passed!')