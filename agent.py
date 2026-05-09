print("Welcome Python world")

import os
import datetime
from dotenv import load_dotenv
import yfinance as yf
import streamlit as st

# These are the modern stable imports for 2026
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_core.tools import tool

load_dotenv()
st.title(" Test Assistant")


#load environment variables
greet_message=os.getenv("greet_message","Hi I'm your assistant")
# 1. Define the Tool
@tool
def get_system_time(query: str) -> str:
    """Returns the current system time. Use this for any questions about 'now' or the time."""
    return str(datetime.datetime.now())

@tool
#add edger api tool
def get_edgar_filings(ticker: str) -> str:
    """Fetches recent SEC EDGAR filings for a given stock ticker. Use this for financial research or company reports."""
    # Placeholder for EDGAR API logic
    return f"Fetching latest SEC filings for {ticker}..."

@tool
#add getStock price 
def get_stock_price(ticker: str) -> str:
    """Fetches the current stock price for a given ticker symbol from Yahoo Finance."""
    try:
        stock = yf.Ticker(ticker)
        price = stock.history(period="1d")["Close"].iloc[-1]
        return f"The current stock price for {ticker} is ${price:.2f}."
    except Exception as e:
        return f"Error fetching stock price for {ticker}: {str(e)}"
    
@tool
#create 

# 2. Setup the Brain (Gemini 2.5 Flash)
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)


# 3. Assemble the Agent
# In v1, 'create_agent' combines the model and tools into one runnable object

tools = [get_system_time,get_edgar_filings,get_stock_price]
agent = create_agent( # method from langchain
    model=llm,
    tools=tools,
    system_prompt="You are a helpful assistant that uses tools to provide accurate info."
)



if __name__ == "__main__":
    print("--- 🤖 Chat Agent Online ---")
    userprompt = st.chat_input("Let's ask the questions here")
    #Display User Message
    if userprompt:
        with st.chat_message("user"):
            st.markdown(userprompt)
    
        # Move the logic inside the 'if userprompt' block to prevent ValidationErrors
        # In v1, the input is passed as a list of messages
        inputs = {"messages": [("user", userprompt)]}

        # We use .invoke() to run the agent loop
        response = agent.invoke(inputs)

        # The result contains the whole conversation; we grab the last message
        final_answer = response["messages"][-1].content
        print("\nFINAL ANSWER:", final_answer)
        
        # Display AI response
        with st.chat_message("assistant"):
            st.markdown(final_answer)