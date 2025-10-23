import time
import sys
import threading 
import http.server
from datetime import datetime, timedelta
import json

try:
	import pyautogui
except ImportError:
	print("This script requires 'pyautogui'. Install with: pip install pyautogui", file=sys.stderr)
	sys.exit(1)


# =========================
# Simple, direct parameters
# =========================
X = 800            # X screen coordinate
Y = 180           # Y screen coordinate
MOVE_DURATION = 0.25  # seconds to move mouse
CLICKS = 1         # number of clicks (0 to skip clicking)
BUTTON = 'left'    # 'left' | 'right' | 'middle'
PRE_DELAY = 2      # seconds to wait before starting (safety)

js = """fetch("http://localhost:8080/%s", {method: "POST", body: JSON.stringify(Array.from(document.querySelectorAll("h3")).map(h3 => h3.innerText))})"""

start_day = 840
days = 3000
today = datetime.now()

def main():
	pyautogui.FAILSAFE = True  # Move mouse to top-left to abort

	if PRE_DELAY > 0:
		time.sleep(PRE_DELAY)

	for i in range(start_day, days):
		date = today - timedelta(days=i)
		date_str = date.strftime("%Y-%m-%d")
		tommorrow_str = (date + timedelta(days=1)).strftime("%Y-%m-%d")

		pyautogui.moveTo(X, Y, duration=MOVE_DURATION)
		if CLICKS > 0:
			pyautogui.click(clicks=CLICKS, button=BUTTON)

		for i in range(60):
			pyautogui.press("backspace")

		pyautogui.typewrite("news bbc business after:" + date_str + " before:" + tommorrow_str)

		pyautogui.press("enter")

		time.sleep(1)

		pyautogui.moveTo(1300, 600, duration=MOVE_DURATION)
		pyautogui.click(clicks=CLICKS, button=BUTTON)

		pyautogui.typewrite(js % date_str)

		pyautogui.press("enter")

		time.sleep(2)

	# =========================
	# Actions (edit directly)
	# =========================
	# Type exact text:
	# pyautogui.typewrite("hello world")

	# Press single keys in sequence:
	# pyautogui.press('enter')
	# pyautogui.press('tab')

	# Use a hotkey combo:
	# pyautogui.hotkey('ctrl', 'l')
	# pyautogui.hotkey('ctrl', 'c')

f = open("news.txt", "a")

class RequestHandler(http.server.SimpleHTTPRequestHandler):
	def do_POST(self):
		date_str = self.path.split('/')[-1]
		content_length = int(self.headers['Content-Length'])
		post_data = self.rfile.read(content_length)
		f.write(date_str + "\n")
		self.send_response(200)
		self.end_headers()
		f.write("\t" + "\n\t".join(json.loads(post_data.decode('utf-8'))) + "\n")
		f.flush()

def start_server():
	server = http.server.HTTPServer(('localhost', 8080), RequestHandler)
	server.serve_forever()

if __name__ == '__main__':
	thread = threading.Thread(target=start_server)
	thread.start()
	main()
	thread._stop()
