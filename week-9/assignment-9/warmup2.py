import requests

response = requests.get("https://api.agify.io/?name=michael")

data = response.json()

print("Name:", data["name"])
print("Predicted Age:", data["age"])

birthday = data.get("birthday", "Birthday not available")
print("Birthday:", birthday)