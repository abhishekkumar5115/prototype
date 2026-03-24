def alert_service(event):
    if event["eventType"] == "LOGIN_FAILED":
        print(f"[ALERT] Failed login for {event['userId']}")