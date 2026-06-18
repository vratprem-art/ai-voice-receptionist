from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import json

app = FastAPI(title="AI Voice Agent Backend")

@app.post("/vapi/webhook")
async def handle_vapi_webhook(request: Request):
    """
    Webhook endpoint configured in Vapi.ai.
    This receives mid-call events, transcription data, and function call requests.
    """
    data = await request.json()
    event_type = data.get("message", {}).get("type")

    print(f"[*] Received Webhook Event: {event_type}")

    if event_type == "function-call":
        function_name = data["message"]["functionCall"]["name"]
        parameters = data["message"]["functionCall"]["parameters"]
        
        if function_name == "check_calendar_availability":
            date = parameters.get("date")
            print(f"[*] AI requested calendar check for {date}")
            # Mock database lookup
            available_slots = ["10:00 AM", "2:00 PM", "4:30 PM"]
            
            # Return data back to the AI so it can speak it to the user
            return JSONResponse({
                "results": [
                    {"toolCallId": data["message"]["functionCall"]["id"], "result": f"Available slots: {', '.join(available_slots)}"}
                ]
            })

    elif event_type == "end-of-call-report":
        summary = data["message"].get("summary")
        recording_url = data["message"].get("recordingUrl")
        print(f"[*] Call Ended. Summary: {summary}")
        print(f"[*] Recording: {recording_url}")
        # Here we would send an SMS/Slack alert to the business owner
        
    return JSONResponse({"status": "success"})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
