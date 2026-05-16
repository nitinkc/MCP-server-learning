
import datetime

def trace(event, payload):
    print({
        'time': datetime.datetime.utcnow().isoformat(),
        'event': event,
        'payload': payload
    })
