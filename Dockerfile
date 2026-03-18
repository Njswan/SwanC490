FROM python:3.12-slim
LABEL authors="nicho"

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    portaudio19-dev \
    unzip \
    wget \
    && rm -rf /var/lib/apt/lists/*

RUN pip install vosk pyaudio flake8 requests python-dotenv pytest nicegui\
    langchain langchain-ollama langchain-community langchain-core

RUN wget https://alphacephei.com/vosk/models/vosk-model-en-us-0.22-lgraph.zip \
    && unzip vosk-model-en-us-0.22-lgraph.zip \
    && rm vosk-model-en-us-0.22-lgraph.zip

COPY ./main.py .
COPY tests/testmodule.py .
COPY ./clinton.wav .
COPY ./HttpClient.py .
COPY ./Agent0.py .
COPY ./Gooey.py .
COPY ./customthemes.py .
COPY ./dbmang.py .
##COPY ./.env .
COPY ./voice.wav .
COPY ./Mybookings.csv .
COPY ./testdb.sqlite3 .
COPY tests/Networktest.py .

CMD ["python", "testmodule.py"]
##CMD ["python", "Networktest.py"]