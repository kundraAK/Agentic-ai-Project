import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.environ.get("OPEN_AI_API_KEY"))

def generate_image(topic: str) -> str:
    """
    Generates an image URL for the given topic using DALL-E 3.
    """
    prompt = f"Just give me a high-quality professional AI generated illustration of for the given topic: {topic}"

    try:
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            n=1,
            size="1024x1024"
        )
        # The URL is found in data[0].url
        image_url = response.data[0].url
        return image_url
    except Exception as e:
        return f"Error: {e}"