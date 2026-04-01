import requests

API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
HEADERS = {
    "Authorization": "Bearer YOUR_HUGGINGFACE_API_KEY"
}

def summarize_text(text):
    payload = {
        "inputs": text,
        "parameters": {
            "max_length": 130,
            "min_length": 30,
            "do_sample": False
        }
    }

    response = requests.post(API_URL, headers=HEADERS, json=payload)

    if response.status_code != 200:
        return f"Error: {response.status_code}, {response.text}"

    result = response.json()
    return result[0]['summary_text']


if __name__ == "__main__":
    sample_text = """
    Artificial Intelligence is transforming industries by enabling automation,
    improving decision-making, and enhancing productivity across sectors.
    """

    summary = summarize_text(sample_text)
    print("Summary:", summary)
