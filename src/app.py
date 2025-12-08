import streamlit as st
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import pandas as pd
import sqlite3

# 1. Page Setup
st.set_page_config(page_title="Talk-to-DB Agent", page_icon="🤖")
st.title("🤖 AI SQL Assistant")

# 2. Load Environment Variables
load_dotenv()

# 3. Setup the Agent (Cached so it doesn't reload on every message)
@st.cache_resource
def get_agent():
    # Connect to DB
    db_path = "sqlite:///data/ecommerce.db"
    db = SQLDatabase.from_uri(db_path)
    
    # Setup LLM (Gemini)
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0
    )
    
    # Create Agent
    agent = create_sql_agent(
        llm=llm,
        db=db,
        agent_type="zero-shot-react-description",
        verbose=True
    )
    return agent

agent = get_agent()

# 4. Sidebar: Database Preview (The "Trust" Factor)
with st.sidebar:
    st.header("📊 Database Preview")
    st.markdown("Here is the live data the AI is reading:")
    
    # Connect to SQLite just for the preview
    conn = sqlite3.connect('data/ecommerce.db')
    
    # Show Customers
    st.subheader("Customers Table")
    df_customers = pd.read_sql("SELECT * FROM customers LIMIT 5", conn)
    st.dataframe(df_customers, hide_index=True)
    
    # Show Orders
    st.subheader("Orders Table")
    df_orders = pd.read_sql("SELECT * FROM orders LIMIT 5", conn)
    st.dataframe(df_orders, hide_index=True)
    
    conn.close()

# 5. Chat Interface Logic
# Initialize chat history if it doesn't exist
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assistant", "content": "Hi! I'm connected to your Sales Database. Ask me anything!"}]

# Display previous messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# Handle new user input
if prompt := st.chat_input("Ask a question (e.g., 'Who spent the most money?')..."):
    # 1. Display user message immediately
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    
    # 2. Get AI Response
    with st.chat_message("assistant"):
        try:
            # Run the agent
            response = agent.invoke(prompt)
            output_text = response.get("output")
            
            # Display answer
            st.write(output_text)
            
            # Save to history
            st.session_state.messages.append({"role": "assistant", "content": output_text})
            
        except Exception as e:
            st.error(f"An error occurred: {e}")