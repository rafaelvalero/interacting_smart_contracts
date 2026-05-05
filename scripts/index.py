"""
Original https://docs.metamask.io/services/reference/ethereum/quickstart/
I create a .env with my API_KEY
To check key
curl https://mainnet.infura.io/v3/<YOUR-API-KEY> \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc": "2.0", "method": "eth_blockNumber", "params": [], "id": 1}'

To run this python

python index.py
"""
import requests
import json
import os
from pathlib import Path
from dotenv import load_dotenv

# 1. Get the directory where THIS script is located
script_dir = Path(__file__).resolve().parent

# 2. Join it with the filename
dotenv_path = script_dir / '.env'

# 3. Load it
status = load_dotenv(dotenv_path=dotenv_path,
                     verbose = True)

print(f"Looking for .env at: {dotenv_path}")
print(f"Found it? {dotenv_path.exists()}")
print('status: ', status)
# Access the variable
api_key = os.getenv("API_KEY")
print(f"Using API Key: {api_key}")

url = f"https://mainnet.infura.io/v3/{api_key}"

payload = {
  "jsonrpc": "2.0",
  "method": "eth_blockNumber",
  "params": [],
  "id": 1
}

headers = {'content-type': 'application/json'}

response = requests.post(url, data=json.dumps(payload), headers=headers).json()

print(response)