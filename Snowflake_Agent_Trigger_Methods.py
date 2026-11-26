#POST 
## /api/v2/databases/URBANASSIST_DB/schemas/INTELLIGENCE/agents/URBANASSIST_360_AGENT:run

## --- Python Script

import os

import requests

ACCOUNT_URL = "https://wfc57449.us-east-1.snowflakecomputing.com"
ENDPOINT = "/api/v2/databases/URBANASSIST_DB/schemas/INTELLIGENCE/agents/URBANASSIST_360_AGENT:run"

response = requests.post(
    ACCOUNT_URL + ENDPOINT,
    # A programmatic access token for a user whose role can use this agent.
    headers={"Authorization": f"Bearer {os.environ['SNOWFLAKE_PAT']}"},
    json={
        "messages": [
            {
                "role": "user",
                "content": [{"type": "text", "text": "What can you help me with?"}],
            }
        ],
        "stream": False,
    },
)
if not response.ok:
    raise RuntimeError(f"{response.status_code}: {response.text}")
for item in response.json()["content"]:
    if item["type"] == "text":
        print(item["text"])