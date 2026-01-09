# Part 6 - Single File Upload to AWS Lambda
import requests
import base64
from datetime import datetime

# AWS Lambda URL
URL = "https://iwwmjxlpdlbyyp2a6rt3uyfkxy0tdxyd.lambda-url.us-east-1.on.aws/"

# The contents of the file to be sent
message_text = "Hello AWS! This is a file from my laptop."

# Base 64 encode the file contents
encoded_message = base64.b64encode(message_text.encode('utf-8')).decode('utf-8')

# Create a unique filename using the current time
timestamp = datetime.now().strftime("%H%M%S")
unique_filename = f"my_file_{timestamp}.txt"

# Prepare the data to be sent
data_to_send = {
    "filename": unique_filename,
    "file": encoded_message
}

print(f"Sending {unique_filename} to AWS...")
# Send the POST request to AWS Lambda
response = requests.post(URL, json=data_to_send)

# Check the response
if response.status_code == 200:
    print("Success!")
    print(f"Response from Lambda: {response.text}")
else:
    print(f"Failed. Status code: {response.status_code}")
    print(f"Error details: {response.text}")