
import json
import os
import sys
from google import genai
from dotenv import load_dotenv

#Initialization
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

#Logging Data
def log_research(query, analysis):
  """ Appends each research session to a local text file"""
  with open("research_log.txt", "a", encoding="utf-8") as f:
    f.write(f"\nQUESTION: {query}\nANALYSIS:\n{analysis}\n")
    f.write("-" * 50 + "\n")
#Research Analysis Function

def get_research_analysis(query):
    """Executes the Handshake using the NEW Google GenAI library."""
    try:
        # We use 'models.generate_content' in the new library
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"""
            You are a scientific research mentor. 
            Break the following question into a subset of questions. 
            Give proper reasoning and cite references.
            Return STRICTLY JSON with keys: 'sub_questions', 'reasoning', 'citations', 'final_answer'.
            
            USER QUESTION: {query}
            """,
            config={
                'response_mime_type': 'application/json',
                'temperature': 0
            }
        )
        return response.text
    except Exception as e:
        return f"Error: {e}"

def main():
    print("--- Scientific Research Assistant CLI ---")
    while True:
        # 1. We name the variable 'user_query'
        user_query = input("\n Research Question (or exit): ")

        if user_query.lower() == "exit":
            print("Shutting down...Goodbye!")
            sys.exit(0)
        
        # 2. FIX: Use 'user_query' here, not 'query'
        analysis = get_research_analysis(user_query)
        
        try:
            data = json.loads(analysis)
            pretty_json = json.dumps(data, indent=4)

            print(f"\nAI Research Report:")
            print(pretty_json)

            # 3. FIX: Uncomment this to finally create your file!
            log_research(user_query, pretty_json) 
            print("\n[System: Research logged successfully.]")

        except Exception as e:
            print(f"\nAI Analysis (Raw Error or Text):")
            print(analysis)

        print("-" * 40)


if __name__ == "__main__":
  main()