import json
import requests

BASE = "https://jsonplaceholder.typicode.com"

# ① Get a resource
r = requests.get(f"{BASE}/todos", params={"userId": 1})
print("GET status:", r.status_code)

# ② Check before using
if r.status_code != 200:
    raise SystemExit(1)

todos = r.json()

# ③ Save to a JSON file
with open("todos_user1.json", "w", encoding="utf-8") as f:
    json.dump(todos, f, indent=2, ensure_ascii=False)
print("Saved", len(todos), "todos")

# ④ Create a resource and save the result
new_todo = {"title": "Check OTA report", "completed": False, "userId": 1}
r2 = requests.post(f"{BASE}/todos", json=new_todo)
print("POST status:", r2.status_code)

if r2.status_code != 201:
    raise SystemExit(1)

with open("created_todo.json", "w", encoding="utf-8") as f:
    json.dump(r2.json(), f, indent=2, ensure_ascii=False)
print("Saved created todo, id:", r2.json()["id"])