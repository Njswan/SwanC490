import wave
import json
import vosk

MODEL_PATH = 'vosk-model-en-us-0.22-lgraph'


def test_transcription():
    model = vosk.Model(MODEL_PATH)
    recognizer = vosk.KaldiRecognizer(model, 16000)

    wf = wave.open('clinton.wav', 'rb')

    text = ''
    with open('Filetranscript.txt', 'a+') as file:
        while True:
            data = wf.readframes(4000)
            if len(data) == 0:
                break

            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text += result.get('text', '') + ' '
                if text:
                    file.write(text + "\n")


    final = json.loads(recognizer.FinalResult())
    text += final.get('text', '')

    wf.close()

    assert len(text.strip()) > 0, 'No speech detected'
    print(f'Transcribed: {text}')


if __name__ == '__main__':
    test_transcription()
    print('\nTest passed!')
