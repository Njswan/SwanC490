import os
import wave
import json
import vosk
import pyaudio



MODEL_PATH = "vosk-model-en-us-0.22-lgraph"


def check_model():
    if not os.path.exists(MODEL_PATH):
        print("ERROR VOSK MODEL NOT FOUND")
        exit(1)


def get_user_choice():
    choice = input("Will you be speaking or playing a file? (1 = speak, 2 = file): ")
    while choice not in ("1", "2"):
        print("ERROR CHOICE INVALID")
        choice = input("Please enter 1 for speaking or 2 for file: ")
    return choice


def list_audio_devices(p):
    for i in range(p.get_device_count()):
        device_info = p.get_device_info_by_index(i)
        if device_info.get("maxInputChannels") > 0:
            print(f"Input Device ID {i}: {device_info.get('name')}")


def get_device_index(p):
    INPUT_DEVICE_INDEX = int(input("Please enter the ID number of the device: "))
    device_confirm = p.get_device_info_by_index(INPUT_DEVICE_INDEX)
    print(device_confirm)
    return INPUT_DEVICE_INDEX


def live_speech_recognition(recognizer):
    p = pyaudio.PyAudio()
    list_audio_devices(p)
    INPUT_DEVICE_INDEX = get_device_index(p)

    stream = p.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=16000,
        input=True,
        frames_per_buffer=8192,
        input_device_index=INPUT_DEVICE_INDEX,
    )
    stream.start_stream()

    try:
        while True:
            data = stream.read(8192, exception_on_overflow=False)
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")
                if text:
                    print(f"Words recognized: {text}")
                    with open("Spoken_words.txt", "w+") as file:
                        file.write(text + "\n")

    except KeyboardInterrupt:
        print("Speech recognition terminated, have a nice day.")
    finally:
        stream.stop_stream()
        stream.close()
        p.terminate()


def file_transcription(recognizer):
    filename = input("please enter filename:")
    wf = wave.open(filename, "rb")

    all_text = []

    with open("Filetranscript.txt", "w+") as file:
        while True:
            data = wf.readframes(4000)
            if len(data) == 0:
                break
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")
                if text:
                    file.write(text + "\n")
                    all_text.append(text)

        final = json.loads(recognizer.FinalResult())
        if final.get("text"):
            file.write(final["text"] + "\n")
            all_text.append(final["text"])

    print(" ".join(all_text))
    wf.close()
    print("\nDone.")


def main():
    check_model()

    model = vosk.Model(MODEL_PATH)
    recognizer = vosk.KaldiRecognizer(model, 16000)

    choice = get_user_choice()

    if choice == "1":
        live_speech_recognition(recognizer)
    elif choice == "2":
        file_transcription(recognizer)


if __name__ == "__main__":
    main()
