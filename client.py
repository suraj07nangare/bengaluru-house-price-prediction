import requests
import os

# Fetch from environment, fallback to localhost for development
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/predict")


def get_prediction(data: dict):
    try:
        response = requests.post(API_URL, json=data, timeout=10)

        if response.status_code != 200:
            return {"error": f"API Error: {response.status_code} - {response.text}"}

        return response.json()

    except requests.exceptions.ConnectionError:
        return {"error": "Unable to connect to API. Is FastAPI running?"}
    except requests.exceptions.Timeout:
        return {"error": "API request timed out."}
    except Exception as e:
        return {"error": str(e)}