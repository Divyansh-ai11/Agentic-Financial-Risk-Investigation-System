
from google import genai
from config import GEMINI_API_KEY

# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

# Send a simple test request
response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents="Explain what financial transaction risk investigation means in two simple sentences."
)

# Display Gemini response
print("Gemini connection successful!")
print(response.text)
