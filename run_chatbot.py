import os
import sys
from dotenv import load_dotenv

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables
load_dotenv()

from src.chatbot import DoctorChatbot

def main():    # Get API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or not api_key.startswith("sk-"):
        print("Error: Please set a valid OpenAI API key in the OPENAI_API_KEY environment variable")
        print("Example: $env:OPENAI_API_KEY = 'sk-your-api-key'")
        exit(1)
    
    try:
        # Create and start chatbot
        chatbot = DoctorChatbot(api_key)
        chatbot.start_session()
    except KeyboardInterrupt:
        print("\nGoodbye!")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
