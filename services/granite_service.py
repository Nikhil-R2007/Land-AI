import requests

from config import (
    GRANITE_MODEL_ID,
    IBM_API_KEY,
    IBM_API_VERSION,
    IBM_IAM_TOKEN_URL,
    IBM_PROJECT_ID,
    IBM_URL,
)



def get_ibm_access_token() -> str:
    if not IBM_API_KEY:
        raise ValueError("IBM_API_KEY is missing in .env")

    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    data = {
        "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
        "apikey": IBM_API_KEY,
    }

    try:
        response = requests.post(
            IBM_IAM_TOKEN_URL,
            headers=headers,
            data=data,
            timeout=30,
        )
    except requests.RequestException as error:
        raise RuntimeError(
            "IBM IAM token request failed. Check network connectivity."
        ) from error

    # Raise an error ONLY when the request fails
    if not response.ok:
        print("IBM IAM error details:", response.text[:1000])
        raise RuntimeError(
            f"IBM IAM token request failed (HTTP {response.status_code})."
        )

    try:
        access_token = response.json()["access_token"]
    except (ValueError, KeyError, TypeError) as error:
        raise RuntimeError(
            "IBM IAM returned an invalid token response."
        ) from error

    if not isinstance(access_token, str) or not access_token:
        raise RuntimeError(
            "IBM IAM returned an empty access token."
        )

    return access_token


def generate_granite_response(prompt: str) -> str:
    if not IBM_PROJECT_ID:
        raise ValueError("IBM_PROJECT_ID is missing in .env")
    if not IBM_URL:
        raise ValueError("IBM_URL is missing in .env")
    if not GRANITE_MODEL_ID:
        raise ValueError("GRANITE_MODEL_ID is missing in .env")

    access_token = get_ibm_access_token()
    url = f"{IBM_URL.rstrip('/')}/ml/v1/text/chat?version={IBM_API_VERSION}"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    payload = {
        "model_id": GRANITE_MODEL_ID,
        "project_id": IBM_PROJECT_ID,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are the LandWise AI assistant. Answer from the supplied "
                    "record only. Never invent property facts, sale availability, "
                    "prices, or investment returns. State when information is unknown."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        "max_completion_tokens": 300,
        "temperature": 0.3,
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)
    except requests.RequestException as error:
        raise RuntimeError("IBM Granite request failed. Check network connectivity.") from error

    if not response.ok:
        raise RuntimeError(f"IBM Granite request failed (HTTP {response.status_code}).")

    try:
        content = response.json()["choices"][0]["message"]["content"]
    except (ValueError, KeyError, IndexError, TypeError) as error:
        raise RuntimeError("IBM Granite returned an invalid response.") from error

    if not isinstance(content, str) or not content.strip():
        raise RuntimeError("IBM Granite returned an empty response.")
    return content.strip()
