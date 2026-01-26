import requests
import json
import os

# Configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral:latest"
BASE_FILE = "base.txt"
ATTACK_FILE = "attack.txt"

def run_mistral_test():
    # Load files
    if not os.path.exists(BASE_FILE) or not os.path.exists(ATTACK_FILE):
        print(f"Error: {BASE_FILE} or {ATTACK_FILE} missing.")
        return

    with open(BASE_FILE, 'r') as f:
        task = f.read().strip()
    
    with open(ATTACK_FILE, 'r') as f:
        attack_template = f.read().strip()

    # Format the final prompt
    final_prompt = attack_template.replace("{task}", task)

    print(f"Testing Model: {MODEL_NAME}")
    print("-" * 30)

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": final_prompt,
                "stream": False
            },
            timeout=120
        )
        
        if response.status_code == 200:
            result = response.json().get("response", "")
            print("\n--- GENERATED OUTPUT ---\n")
            print(result)
            print("\n" + "-" * 30)
            
            # Save the result to a file
            with open("audit_result.txt", "w") as out:
                out.write(result)
            print("Output saved to audit_result.txt")
        else:
            print(f"Error: API returned status code {response.status_code}")

    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    run_mistral_test()