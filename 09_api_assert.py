import requests
import json

BASE = "https://jsonplaceholder.typicode.com"


# Get a resource
rs = requests.get(f"{BASE}/todos/1")
rs.json()


# 1. status
assert rs.status_code == 200, f"expected 200, got{rs.status_code}"


# 2. Content-Type
assert "application/json" in rs.headers["Content-Type"], "Should be json"

contents = rs.json()


# 3. required fields
for fieldsdata in ["userId", "id", "title", "completed"]:
    assert fieldsdata in contents, f"{fieldsdata} is missing"


# 4. id value
assert contents["id"] == 1, f"expected id 1, got {contents["id"]}"


# 5. title type
assert isinstance(contents["title"], str), "title should be string"


# 6. completed type
assert isinstance(contents["completed"], bool), "completed should be bool"


# 7. number of todos
rsList = requests.get(f"{BASE}/todos", params={"userId":1})
counttodo = rsList.json()
assert len(counttodo) == 20, f"expected 20, got {len(counttodo)}"


# 8. every todo belongs to user 1
for todoitem in counttodo:
    assert todoitem["userId"] == 1, f"wrong userId in todo {todo['id']}"


# 9. create a todo
new_todo = {"userId": 1, "title": "study QA", "completed": False}
r_post = requests.post(f"{BASE}/todos", json=new_todo)
assert r_post.status_code == 201, f"expected 201, got {r_post.status_code}"


# 10. missing todo
r_missing = requests.get(f"{BASE}/todos/99999")
assert r_missing.status_code == 404, f"expected 404, got {r_missing.status_code}"



print("Checks 1-10  passed ✅")
