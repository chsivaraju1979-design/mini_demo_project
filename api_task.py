import urllib.request
import json

url = "https://catfact.ninja/fact"

req = urllib.request.Request(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())

print("=== Random Cat Fact ===")
print(data["fact"])
print("Complete JSON Response:")
print(data)