from langchain_ollama import ChatOllama
from langchain_community.document_loaders import CSVLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.output_parsers import JsonOutputParser
from langchain_ollama.embeddings import OllamaEmbeddings
from HttpClient import login, getmeetingrooms, bookroom, getbookings

model = ChatOllama(model="llama3.2:3b")


def search():
    # Get everything
    loader = CSVLoader("Mybookings.csv")
    csv_data = loader.load()
    accessToken = login()
    server_bookings = getbookings(accessToken)
    rooms = getmeetingrooms(accessToken)
    # Read what you said
    with open("Filetranscript.txt", "r") as file:
        query = file.read().strip()

    print(f"Query from voice: {query}")

    template = """
            if you succeed with the users request begin your response with Success,  ; then whatever your
            response is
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
            Step 5: Answer accurately and check your work a second time before 
            responding. Include the meetings starting time, ending time, 
            meeting room number, and booking id in that order. Provide a concise 
            summary ensuring all rooms that match the requested query are listed 
            concisely and accurately. Do not be whiny.
            Step 6: if asked about availability, the bookings only contianed booked entries, so the lack of an entry at 
            the time you are looking at indicates it is available, the second id on the bookings is the room id the firs
            t is the booking id
            Step 6: If you failed to find the requested information prefix your response with Failure
            If you succeeded in finding the requested information prefix your response with Success
            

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
    print(response)
    return response
if __name__ == "__main__":
    print("SCRIPT STARTED")
    search()
