import json
import os
import urllib.request
from datetime import datetime, timezone

FOREX_FACTORY_URL = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"
DISCORD_WEBHOOK = os.environ["DISCORD_WEBHOOK"]

def get_calendar():
    request = urllib.request.Request(
        FOREX_FACTORY_URL,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))

def send_to_discord(event):
    currency = event.get("country", "Unknown")
    title = event.get("title", "Unknown event")
    impact = event.get("impact", "Unknown")
    forecast = event.get("forecast", "-")
    previous = event.get("previous", "-")
    event_time = event.get("date", "")

    message = {
        "embeds": [{
            "title": f"🔴 HIGH IMPACT — {currency}",
            "description": f"**{title}**",
            "color": 16711680,
            "fields": [
                {
                    "name": "🕐 Time",
                    "value": str(event_time),
                    "inline": False
                },
                {
                    "name": "📊 Forecast",
                    "value": str(forecast or "-"),
                    "inline": True
                },
                {
                    "name": "📈 Previous",
                    "value": str(previous or "-"),
                    "inline": True
                }
            ],
            "footer": {
                "text": "Forex Factory Calendar"
            }
        }]
    }

    data = json.dumps(message).encode("utf-8")

    request = urllib.request.Request(
        DISCORD_WEBHOOK,
        data=data,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "ForexNewsBot"
        },
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        print("Discord response:", response.status)

def main():
    events = get_calendar()

    for event in events:
        if event.get("impact") == "High":
            send_to_discord(event)

if __name__ == "__main__":
    main()
