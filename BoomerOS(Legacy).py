# BoomerOS
# Original creator: FishFeel Studios/SuperSuperCCYT
# Copyright (c) 2026 FishFeel Studios/SuperSuperCCYT
# Licensed under the zlib License.
# See LICENSE for details.

import os
import time
import sys
import urllib.request
import urllib.error
import shutil
from pathlib import Path

VERSION = "1.0.3"


def clear():
	os.system("cls" if os.name == "nt" else "clear")


def restart():
	os.execv(sys.executable, [sys.executable] + sys.argv)


clear()

print(f"BoomerOS V{VERSION} (Legacy)")
print("This project is so small, it could fit into a floppy disk!")
print("Type 'help' for a list of commands")

while True:
	cmd = input("BoomerOS> ").strip().lower()

	if cmd == "help":
		clear()
		print("Here are some commands you can run:")
		print("end: Ends BoomerOS")
		print("update: Checks for updates")
		print("home: Restarts BoomerOS")
		print("clear: Clears the terminal")
		print("about: Opens the About menu")
		print("Type 'back' to return")

		while input("Help> ").strip().lower() != "back":
			print("Unknown command. Type 'back'.")

		clear()

	elif cmd == "update":
		import os
import sys
import time
import shutil
import urllib.request
from pathlib import Path


def update_boomeros():
	print("Checking for updates...")

	url = "https://raw.githubusercontent.com/SuperSuperCCYT/BoomerOS-Legacy-/main/BoomerOS%28Legacy%29.py"

	try:
		request = urllib.request.Request(
			url,
			headers={"User-Agent": "BoomerOS-Legacy-Updater/1.0"}
		)

		with urllib.request.urlopen(request, timeout=15) as response:
			newest = response.read()

		file = Path(__file__).resolve()
		current = file.read_bytes()

		if not newest.strip():
			raise ValueError("Downloaded file is empty.")

		compile(newest, str(file), "exec")

		if current.replace(b"\r\n", b"\n") == newest.replace(b"\r\n", b"\n"):
			print("No updates available.")
			time.sleep(3)
			return

		shutil.copy2(file, str(file) + ".bak")

		temp = file.with_name(file.name + ".tmp")
		temp.write_bytes(newest)
		os.replace(temp, file)

		print("Update installed! Restarting...")
		time.sleep(3)
		os.execv(sys.executable, [sys.executable] + sys.argv)

	except (OSError, SyntaxError, ValueError) as error:
		print("Update failed:", error)
		time.sleep(3)

	elif cmd == "end":
		print("Ending...")
		time.sleep(2)
		clear()
		print("BoomerOS stopped")
		sys.exit()

	elif cmd == "home":
		print("Restarting...")
		restart()

	elif cmd == "clear":
		clear()

	elif cmd == "about":
		clear()
		print("=== About BoomerOS ===")
		print(f"Version: {VERSION} (BETA)")
		print("Creator: FishFeel Studios/SuperSuperCCYT")
		print("Type 'back' to return")

		while input("About> ").strip().lower() != "back":
			print("Unknown command. Type 'back'.")

		clear()

	else:
		print("Didn't understand that command.")
