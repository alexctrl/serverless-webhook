from datetime import datetime, timezone

import functions_framework


@functions_framework.http
def hello_webhook(request):
    """HTTP-triggered Cloud Function that returns a greeting and the current UTC time."""
    return {
        "message": "Hello, World!",
        "time": datetime.now(timezone.utc).isoformat(),
    }
