from langchain_ollama import ChatOllama
from langchain_community.document_loaders import CSVLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from HttpClient import login, getmeetingrooms, getbookings

model = ChatOllama(model="llama3.2:3b")

KEYWORDS = ["room", "booking", "id", "time", "available"]


def search():
    """Search bookings using voice query and LLM."""
    loader = CSVLoader("Mybookings.csv")
    csv_data = loader.load()
    access_token = login()
    server_bookings = getbookings(access_token)
    rooms = getmeetingrooms(access_token)

    with open("Filetranscript.txt", "r") as file:
        query = file.read().strip()

    print(f"Query from voice: {query}")

    template = """
        You have THREE data sources. You MUST check ALL THREE before answering.
        Do NOT answer from only one source. If the data in the CSV file does
        not seem to match your expectations, move on to the server bookings.

        SOURCE 1 - Local CSV bookings: {csv_data}
        SOURCE 2 - Server bookings: {server_bookings}
        SOURCE 3 - Available rooms: {rooms}

        Step 1: Read the question
        Step 2: Check ALL THREE sources above
        Step 3: If the CSV does not have what you need, use server bookings
        Step 4: Combine the relevant information from all matching sources
        Step 5: Answer accurately. Include the meetings starting time, ending
        time, meeting room number, and booking id in that order. Provide a
        concise summary ensuring all rooms that match the requested query are
        listed concisely and accurately.
        Step 6: If asked about availability, the bookings only contain booked
        entries, so the lack of an entry at the time indicates it is available.
        The second id on the bookings is the room id, the first is the
        booking id.

        Question: {query}"""

    prompt = ChatPromptTemplate.from_template(template=template)
    parser = StrOutputParser()
    chain = prompt | model | parser
    response = chain.invoke({
        "csv_data": csv_data,
        "server_bookings": server_bookings,
        "rooms": rooms,
        "query": query
    })

    if response and response.strip():
        has_data = any(
            keyword in response.lower() for keyword in KEYWORDS
        )
        if has_data:
            if not response.strip().lower().startswith("success"):
                response = "Success, " + response
        else:
            if not response.strip().lower().startswith("failure"):
                response = "Failure, " + response
    else:
        response = "Failure, no response generated"

    print(response)
    return response


if __name__ == "__main__":
    print("SCRIPT STARTED")
    search()
