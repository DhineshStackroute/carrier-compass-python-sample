import os
from dotenv import load_dotenv
import google.genai as genai
import requests  # Updated import

load_dotenv()  # Load .env file

api_key = os.getenv("GEMINI_API_KEY")
model= os.getenv("GEMINI_MODEL")

if not api_key:
 
   raise ValueError("GEMINI_API_KEY environment variable is not set")

client = genai.Client(api_key=api_key)


def call_gemini(prompt):
    try:
        response = client.models.generate_content(
            model=model,  # Use a valid model like gemini-1.5-flash
            contents=prompt
        )
        return response.text
    except requests.exceptions.HTTPError as http_error:
        return f"HTTP error occurred: {str(http_error)}"
    except requests.exceptions.RequestException as request_error:
        return f"Request error occurred: {str(request_error)}"
    except Exception as e:
        return f"Error generating response: {str(e)}"

def call_gemini_stream(prompt):
    try:
        response = client.models.generate_content(
            model=model,  # Use a valid model like gemini-1.5-flash
            contents=prompt
        )
        return response.text
    except (requests.exceptions.HTTPError, requests.exceptions.RequestException) as e:
        return f"HTTP/Request error occurred: {str(e)}"
    except Exception as e:
        return f"Error generating response: {str(e)}"
    
# # define method to call ollama
# def call_ollama(prompt):
#     return call_gemini(prompt)