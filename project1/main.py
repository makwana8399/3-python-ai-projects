import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

load_dotenv()

api_key = os.environ.get("OPENAI_API_KEY")
api_base = os.environ.get("OPENAI_API_BASE", "https://openrouter.ai/api/v1")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env")


os.environ["OPENAI_API_KEY"] = api_key
os.environ["OPENAI_API_BASE"] = api_base

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

def main():
    print("\nWelcome! I'm your AI Assistant. Type 'quit' to exit.")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        response = llm.invoke([
            HumanMessage(content=user_input)
        ])

        print("\nAssistant:", response.content)

if __name__ == "__main__":
    main()