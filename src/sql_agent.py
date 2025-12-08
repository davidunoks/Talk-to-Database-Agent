import os
from dotenv import load_dotenv

# 1. Load Environment Variables (Your API Key)
load_dotenv()

# 2. Import LangChain Core Components
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_google_genai import ChatGoogleGenerativeAI

# 3. Setup the Database Connection
# We tell LangChain: "Here is the path to the DB, please treat it as a SQL source."
db_path = "sqlite:///data/ecommerce.db"
db = SQLDatabase.from_uri(db_path)

# 4. Initialize the "Brain" (Gemini)
# Temperature=0 is CRITICAL for code generation. We want logic, not creativity.
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    verbose=True
)

# 5. Create the Agent
# This combines the Brain (llm) with the Tools (db)
agent_executor = create_sql_agent(
    llm=llm,
    db=db,
    agent_type="zero-shot-react-description",
    verbose=True  # This lets us see the AI's "thought process" in the terminal
)

# 6. The Execution Loop
if __name__ == "__main__":
    print("--- Talk-to-Database Agent Started ---")
    print("Type 'exit' to quit.")
    
    while True:
        user_question = input("\nAsk a question about your data: ")
        
        if user_question.lower() in ["exit", "quit"]:
            break
        
        try:
            # The agent takes the question, thinks, queries, and returns the answer
            response = agent_executor.invoke(user_question)
            
            # Use .get('output') to safely extract the answer string
            print(f"\nAI Answer: {response.get('output')}")
            
        except Exception as e:
            print(f"Error: {e}")