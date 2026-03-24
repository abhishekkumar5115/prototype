failed_attempts = {}

def detection_service(event):
    user = event["userId"]
    if event["eventType"] == "LOGIN_FAILED":
        failed_attempts[user] = failed_attempts.get(user,0)+1

        if failed_attempts[user] >= 3:
            print(f"[SECURITY] Brute-force detected for {user}")
