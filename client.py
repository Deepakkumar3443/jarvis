import asyncio
from google import genai
import os

client = genai.Client(os.getenv('GEMINI_API_KEY'))

model = "gemini-3.1-flash-live-preview"
config = {"response_modalities": ["AUDIO"]}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session started")
        # Send content...

if __name__ == "__main__":
    asyncio.run(main())

    response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain how AI works in a few words",
    
)

print(response.text)
