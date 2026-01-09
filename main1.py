# Part 7 - Benchmarking 100 Sequential File Uploads to AWS Lambda

import csv
import requests
import base64
import json
from datetime import datetime
import time

# AWS Lambda URL
URL = "https://iwwmjxlpdlbyyp2a6rt3uyfkxy0tdxyd.lambda-url.us-east-1.on.aws/"


# The contents of the file to be sent
message_text = "This is the same content for 100 files."

# Base 64 encode the file contents
# Transforming the text to bytes, then to base64, then back to text for JSON
encoded_message = base64.b64encode(message_text.encode('utf-8')).decode('utf-8')

results = []
print("Starting benchmark: 100 sequential uploads...")

for i in range(1, 101):
    # Create a unique filename using the current time
    start_time = time.time()
    start_str = datetime.now().strftime("%H:%M:%S.%f")[:-3]

    # Building the request step by step
    data = {
        "filename": f"bench_file_{i}.txt",
        "file": encoded_message
    }

    try:
        # Sending the POST request to AWS Lambda
        response = requests.post(URL, json=data)
        end_time = time.time()
        end_str = datetime.now().strftime("%H:%M:%S.%f")[:-3]

        # Calculate duration in milliseconds
        duration_ms = int((end_time - start_time) * 1000)

        # Storing the result
        results.append([i, start_str, end_str, duration_ms])
        print(f"Call #{i} finished in {duration_ms}ms")

    except Exception as e:
        print(f"Error in call #{i}: {e}")

with open('results_100.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["Call#", "StartTime", "EndTime", "Response time in ms"])
    writer.writerows(results)

print("\nTask 7 Complete!")
print("1. Check 'results_100.csv' on your computer.")
print("2. Verify 100 new files in your S3 Bucket.")