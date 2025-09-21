# Mini Log Line Parser for Week 1
# Example log line (like from Apache web server):
# 180.178.4.50 - - [12/Dec/2010:16:45:26 -0300] "GET /index.html HTTP/1.2" 300 1153'

log_line = '180.178.4.50 - - [12/Dec/2010:16:45:26 -0300] "GET /index.html HTTP/1.2" 300 1153'

# Step 1: Split by spaces
parts = log_line.split()

# Step 2: Extract key information
ip_address = parts[0]
date_time = parts[3].strip("[")
request = parts[5].strip('"')
url = parts[6]
status_code = parts[8]
response_size = parts[9]

# Step 3: Print results
print("=== Log Line Analysis ===")
print("IP Address:", ip_address)
print("Date/Time:", date_time)
print("Request Method:", request)
print("URL:", url)
print("Status Code:", status_code)
