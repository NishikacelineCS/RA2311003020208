import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from flask import Flask, request, jsonify
import time
import requests
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJuYzU3NjZAc3JtaXN0LmVkdS5pbiIsImV4cCI6MTc3NzcwNjMyMSwiaWF0IjoxNzc3NzA1NDIxLCJpc3MiOiJBZmZvcmQgTWVkaWNhbCBUZWNobm9sb2dpZXMgUHJpdmF0ZSBMaW1pdGVkIiwianRpIjoiY2ZkMjJlODQtOTEzMS00MjFlLTk3N2UtZDQ4OTk1N2Q1NDU5IiwibG9jYWxlIjoiZW4tSU4iLCJuYW1lIjoibmlzaGlrYSBjZWxpbmUgYyBzIiwic3ViIjoiNTdlNTNjZWQtZWEzZC00MzI2LTliY2YtMTA5NzRkMDlhMWY5In0sImVtYWlsIjoibmM1NzY2QHNybWlzdC5lZHUuaW4iLCJuYW1lIjoibmlzaGlrYSBjZWxpbmUgYyBzIiwicm9sbE5vIjoicmEyMzExMDAzMDIwMjA4IiwiYWNjZXNzQ29kZSI6IlFrYnB4SCIsImNsaWVudElEIjoiNTdlNTNjZWQtZWEzZC00MzI2LTliY2YtMTA5NzRkMDlhMWY5IiwiY2xpZW50U2VjcmV0IjoicmNLVk1xZXpLWnZWcWV5ViJ9.wizumrMoXQ-lO2SKO0ncqhtnHXM14WnUHD3YDckYSJA"
from vehicle_maintenance_scheduler.scheduler import select_tasks
from logging_middleware.logger import log_request, log_response

app = Flask(__name__)

@app.route('/test', methods=['POST'])
def test():
    start = time.time()

    req_log = log_request(request)

    data = request.json

    result = {
        "message": "working",
        "data": data
    }

    res_log = log_response(result, start)

    return jsonify({
        "request_log": req_log,
        "response_log": res_log
    })
@app.route('/get-data')
def get_data():
    start = time.time()

    req_log = log_request(request)

    headers = {
        "Authorization": "Bearer " + TOKEN
    }

    # get depots
    depots_res = requests.get("http://20.207.122.201/evaluation-service/depots", headers=headers)
    depots = depots_res.json()
    print("DEPOTS RESPONSE:", depots)

    # get vehicles
    vehicles_res = requests.get("http://20.207.122.201/evaluation-service/vehicles", headers=headers)
    vehicles = vehicles_res.json()
    vehicles_data = vehicles["vehicles"]
    tasks = vehicles_data
    print(depots_res.text)
    print(vehicles_res.text)

    # just taking first depot
    depot = depots["depots"][0]
    max_time = depot["MechanicHours"]

    tasks = vehicles["vehicles"]

    # calling my function
    result_calc = select_tasks(tasks, max_time)

    res_log = log_response(result_calc, start)

    return jsonify({
        "result": result_calc,
        "log": res_log
    })
app.run(debug=True)
