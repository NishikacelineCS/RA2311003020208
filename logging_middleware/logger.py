import time

def log_request(request):
    return {
        "method": request.method,
        "url": request.url,
        "body": request.get_json(silent=True),
        "timestamp": time.time()
    }

def log_response(response, start_time):
    return {
        "response": response,
        "response_time_ms": round((time.time() - start_time) * 1000, 2)
    }