from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a customer support classifier. Classify the query into one of: billing, technical, general. Respond in JSON with keys: category, confidence."),
    ("human", "{query}")
])

parser = JsonOutputParser()

chain = prompt | llm | parser

if __name__ == "__main__":
    result = chain.invoke({"query": "Mera payment fail ho gaya hai but paisa cut ho gaya account se"})
    print(result)