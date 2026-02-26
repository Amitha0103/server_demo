import requests

def ask_llm(prompt):
    url = "http://localhost:1234/v1/completions"

    payload = {
        "model": "phi-2",
        "prompt": prompt,
        "max_tokens": 200,
        "temperature": 0
    }

    headers = {"Authorization": "Bearer lm-studio"}

    response = requests.post(url, json=payload, headers=headers)
    result = response.json()

    return result["choices"][0]["text"]