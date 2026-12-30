import json, unittest, urllib.request, urllib.error, uuid

def call(path, token="", method="GET", key=None):
    headers = {"Authorization": f"Bearer {token}"}
    if key:
        headers["Idempotency-Key"] = key
    req = urllib.request.Request("http://localhost:8000" + path, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, {}

class ApiTest(unittest.TestCase):
    def test_health(self):
        self.assertEqual(call("/health")[0], 200)

    def test_wrong_token(self):
        self.assertEqual(call(f"/api/jobs/{uuid.uuid4()}", "wrong")[0], 401)

    def test_owner_only_and_no_duplicate(self):
        key = str(uuid.uuid4())
        first = call("/api/generate", "change-me-alice", "POST", key)[1]["job_id"]
        again = call("/api/generate", "change-me-alice", "POST", key)[1]["job_id"]
        self.assertEqual(first, again)
        self.assertEqual(call(f"/api/jobs/{first}", "change-me-bob")[0], 404)

if __name__ == "__main__":
    unittest.main()
