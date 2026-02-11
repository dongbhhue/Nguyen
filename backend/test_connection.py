
import os
from openai import OpenAI

# Configure client to point to Ollama
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def test_connection():
    model = "llama3"
    print(f"Attempting to connect to Ollama at {client.base_url} with model '{model}'...")
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        print("✅ Success! Response:", response.choices[0].message.content)
    except Exception as e:
        print(f"❌ Failed: {e}")
        print("\nTroubleshooting tips:")
        print("1. Check if Ollama is running.")
        print("2. Check if 'llama3' model is pulled ('ollama list').")
        print("3. If using Docker, ensure port 11434 is mapped.")

if __name__ == "__main__":
    test_connection()
