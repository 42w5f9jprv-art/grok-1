import os
import requests

# The user has provided the API key directly.
API_KEY = "xai-PmSWmdxCwmNfnSSfLeSVS6wPosapJLM8kGK6tigw4bK2zq6k8jsu34GDb2wea5wRZMdm9Z87tiEopgEv"
API_ENDPOINT = "https://api.grok.ai/v1/chat/completions" # This is a hypothetical endpoint

def query_grok(prompt: str):
    """
    Sends a prompt to the Grok AI API and returns the response.
    """
    if not API_KEY:
        return "Error: API key is not set."

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "grok-1", # Or another model name
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
    }

    try:
        response = requests.post(API_ENDPOINT, headers=headers, json=data)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        return f"An error occurred: {e}"

if __name__ == "__main__":
    test_prompt = "Explain the importance of low-latency LLMs"
    print(f"Querying Grok AI with prompt: '{test_prompt}'")
    api_response = query_grok(test_prompt)
    print("Response:")
    print(api_response)
