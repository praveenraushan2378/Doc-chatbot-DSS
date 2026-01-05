import os
import sys
from dotenv import load_dotenv
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from src.agents.disease_mapping_agent_new import DiseaseMappingAgent

def test_disease_mapping():
    # Load environment variables from .env file
    load_dotenv()
    
    # Get API key from environment variable
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Please set OPENAI_API_KEY in your .env file")
        return

    # Initialize agent
    agent = DiseaseMappingAgent(api_key)
    
    # Test with sample symptoms
    symptoms = ["fever", "cough", "fatigue"]
    
    try:
        # Test analyze_symptoms method
        response = agent.analyze_symptoms(symptoms)
        print("\nAnalyze Symptoms Response:")
        print(f"Total symptoms analyzed: {response.total_symptoms_analyzed}")
        print(f"Confidence threshold: {response.confidence_threshold}")
        print("\nDiseases found:")
        for disease in response.diseases:
            print(f"\nName: {disease.name}")
            print(f"Confidence: {disease.confidence}")
            print(f"Matching symptoms: {disease.matching_symptoms}")
    
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_disease_mapping()
