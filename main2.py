# Part 8 - Benchmarking 200 Sequential File Uploads to AWS Lambda with Different
# Threads each one of them with 100 uploads

import threading
import requests
import base64
import time
import csv
from datetime import datetime

# AWS Lambda URL
URL = "https://iwwmjxlpdlbyyp2a6rt3uyfkxy0tdxyd.lambda-url.us-east-1.on.aws/"

# The contents of the file to be sent
MESSAGE = "Hello AWS! This is a file from my laptop."

# Base 64 encode the file contents
# Transforming the text to bytes, then to base64, then back to text for JSON
ENCODED_MESSAGE = base64.b64encode(MESSAGE.encode('utf-8')).decode('utf-8')


# The function to upload 100 files in a thread
def upload_batch(thread_id):
    results = []
    print(f"Thread {thread_id} started...")

    # Upload 100 files
    for i in range(1, 101):
        start_time = time.time()
        start_str = datetime.now().strftime("%H:%M:%S.%f")[:-3]

        # Unique filename for each upload including the thread number
        filename = f"parallel_T{thread_id}_file_{i}.txt"

        # Preparing the data to be sent
        data = {"filename": filename, "file": ENCODED_MESSAGE}

        try:
            # Sending the POST request to AWS Lambda
            requests.post(URL, json=data)
            end_time = time.time()
            end_str = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            duration_ms = int((end_time - start_time) * 1000)
            print(f"Call #{i} in Tread #{thread_id} finished in {duration_ms}ms")

            results.append([i, start_str, end_str, duration_ms])
        except Exception as e:
            print(f"Error in Thread {thread_id}, Call {i}: {e}")

    # Write results to a CSV file specific to the thread
    file_name = f'results_thread_{thread_id}.csv'
    with open(file_name, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Call#", "StartTime", "EndTime", "Response time in ms"])
        writer.writerows(results)
    print(f"Thread {thread_id} finished. Created {file_name}")


# Creating two threads for parallel uploads (8.1)
t1 = threading.Thread(target=upload_batch, args=(1,))
t2 = threading.Thread(target=upload_batch, args=(2,))

t1.start()
t2.start()

# Wait for both threads to complete
t1.join()
t2.join()

print("\nTask 8 Complete! Verify 200 new files in S3 and 2 CSV files on your PC.")