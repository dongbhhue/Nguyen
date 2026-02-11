
import asyncio
import os
import sys

# Add backend to path so we can import services
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from backend.config import settings
from backend.services.openai_service import client, generate_speech

async def test_ollama():
    print(f"Testing Ollama connection at {settings.ollama_base_url} with model {settings.llm_model}...")
    try:
        response = client.chat.completions.create(
            model=settings.llm_model,
            messages=[{"role": "user", "content": "Hello, are you working?"}],
            max_tokens=20
        )
        print("✅ Ollama Connection Successful!")
        print(f"Response: {response.choices[0].message.content}")
        return True
    except Exception as e:
        print(f"❌ Ollama Connection Failed: {e}")
        return False

async def test_tts():
    print("\nTesting gTTS generation...")
    try:
        path = await generate_speech("Hello, this is a test.", voice="en")
        if os.path.exists(path):
            print(f"✅ TTS Generation Successful! File saved at: {path}")
            return True
        else:
            print("❌ TTS File not found after generation.")
            return False
    except Exception as e:
        print(f"❌ TTS Generation Failed: {e}")
        return False

async def main():
    print("Starting Verification...")
    ollama_ok = await test_ollama()
    tts_ok = await test_tts()
    
    if ollama_ok and tts_ok:
        print("\n🎉 All critical services verified successfully!")
    else:
        print("\n⚠️ Some checks failed. Please review the errors.")

if __name__ == "__main__":
    asyncio.run(main())
