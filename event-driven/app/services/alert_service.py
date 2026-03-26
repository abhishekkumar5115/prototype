# def alert_service(event):
#     if event["eventType"] == "LOGIN_FAILED":
#         print(f"[ALERT] Failed login for {event['userId']}")

def alert_service(event):
    raise Exception("Alert service failed ❌")