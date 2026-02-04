FROM python:3.12-slim
LABEL authors="nicho"
WORKDIR /Users/nicho/PycharmProjects/C490TTS
RUN pip install vosk pyaudio
COPY ./main.py /app
CMD ["python","main.py"]