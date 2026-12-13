import sys
import urllib.request
import urllib.error

url = sys.argv[1] if len(sys.argv) > 1 else "https://zenhal-wisecow.duckdns.org"

print("================================")
print("       HTTP HEALTH CHECK")
print("================================")
print(f"Checking URL: {url}")

try:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "HealthChecker/1.0"}
    )

    with urllib.request.urlopen(request, timeout=10) as response:
        print(f"Status Code: {response.status}")
        print("Status: UP")

except urllib.error.HTTPError as error:
    print(f"Status Code: {error.code}")
    print("Status: UP (server responded with an HTTP error)")

except Exception as error:
    print(f"Status: DOWN")
    print(f"Error: {error}")
    sys.exit(1)
