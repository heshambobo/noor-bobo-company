import time
import urllib.parse
import requests

def make_image(prompt, filename):
    for attempt in range(3):
        try:
            url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt)
            url += "?width=1280&height=720&nologo=true"
            response = requests.get(url, timeout=120)
            if response.status_code == 200 and len(response.content) > 10000:
                with open(filename, "wb") as f:
                    f.write(response.content)
                print("image done:", filename)
                return True
        except Exception as e:
            print("image failed, retrying:", e)
        time.sleep(5)
    print("image failed after 3 tries:", filename)
    return False
