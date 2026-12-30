# BoomerOS (Legacy)
# Original Creator: FishFeel Studios/SuperSuperCCYT
# Copyright (c) 2026/2027 FishFeel Studios/SuperSuperCCYT
# Licensed under the zlib License.
# See LICENSE for details.

import os

os.system("cls" if os.name == "nt" else "clear")
print("Loading...")

import subprocess
import time
import sys
import urllib.request
import urllib.error
import shutil
from pathlib import Path

VERSION = "1.2.4"
RUNNING_CODE = Path(__file__).resolve().read_bytes()

import hashlib
import json

UPDATE_AVAILABLE = False

try:
	url = "https://api.github.com/repos/SuperSuperCCYT/BoomerOS-Legacy-/git/trees/main"

	request = urllib.request.Request(
		url,
		headers={"User-Agent": "BoomerOS-UpdateChecker/1.0"}
	)

	with urllib.request.urlopen(request, timeout=5) as response:
		tree = json.load(response)

	for item in tree["tree"]:
		if item["path"] == "BoomerOS-Legacy.py" and item["type"] == "blob":
			data = RUNNING_CODE.replace(b"\r\n", b"\n")
			local_hash = hashlib.sha1(
				b"blob " + str(len(data)).encode() + b"\0" + data
			).hexdigest()

			UPDATE_AVAILABLE = local_hash != item["sha"]
			break

except (OSError, ValueError, KeyError):
	UPDATE_AVAILABLE = False


def clear():
	os.system("cls" if os.name == "nt" else "clear")

	print(f"BoomerOS V{VERSION} (Legacy) (Hide & Seek is getting removed soon!)" + (" (An update is available!)" if UPDATE_AVAILABLE else ""))
	print("This project is so small, it could fit into a floppy disk!... If the floppy disk knows Python!")
	print("Type 'help' for a list of commands")


def restart():
	os.execv(sys.executable, [sys.executable] + sys.argv)


def update_boomeros():
	os.system("cls" if os.name == "nt" else "clear")

	print("Checking for updates...")

	url = "https://raw.githubusercontent.com/SuperSuperCCYT/BoomerOS-Legacy-/refs/heads/main/BoomerOS-Legacy.py"

	try:
		request = urllib.request.Request(
			url,
			headers={"User-Agent": "BoomerOS-Legacy-Updater/1.0"}
		)

		with urllib.request.urlopen(request, timeout=15) as response:
			newest = response.read()

		file = Path(__file__).resolve()
		current = RUNNING_CODE

		if not newest.strip():
			raise ValueError("Downloaded file is empty.")

		compile(newest, str(file), "exec")

		if current.replace(b"\r\n", b"\n") == newest.replace(b"\r\n", b"\n"):
			os.system("cls" if os.name == "nt" else "clear")
			print("No updates available.")
			time.sleep(3)
			clear()
			return

		shutil.copy2(file, str(file) + ".bak")

		temp = file.with_name(file.name + ".tmp")
		temp.write_bytes(newest)
		os.replace(temp, file)

		os.system("cls" if os.name == "nt" else "clear")

		print("Update installed! Restarting...")
		time.sleep(3)
		restart()

	except (OSError, SyntaxError, ValueError) as error:
		print("Update failed:", error)
		time.sleep(3)
		clear()


clear()

while True:
	cmd = input("BoomerOS> ").strip().lower()

	if cmd in ("help", "hlp"):
		os.system("cls" if os.name == "nt" else "clear")
		print("=== Help ===")
		print("-'help'/'hlp': Shows the help menu")
		print("-'end': Stops BoomerOS")
		print("-'update'/'upd': Checks for updates")
		print("-'restart'/'rst': Restarts BoomerOS")
		print("-'clear'/'cls': Clears the terminal")
		print("-'games'/'gm': Takes you to the game hub to play games")
		print("-'changelog'/'chlog': Shows you what has been added or changed with each version (oldest is when the changelog was added)")
		print("-'settings'/'setn': Brings you to settings")
		print("Type 'back' to return")

		while input("Help> ").strip().lower() != "back":
			print("Unknown command. Type 'back'.")

		clear()

	elif cmd in ("update", "upd"):
		update_boomeros()

	elif cmd == "end":
		os.system("cls" if os.name == "nt" else "clear")
		print("Ending...")
		time.sleep(2)
		os.system("cls" if os.name == "nt" else "clear")
		print("BoomerOS stopped")
		sys.exit()

	elif cmd in ("restart", "rst"):
		os.system("cls" if os.name == "nt" else "clear")
		print("Restarting...")
		restart()

	elif cmd in ("games", "gm"):
		os.system("cls" if os.name == "nt" else "clear")
		print("=== Games ===")
		print("(1) Hide & Seek: You are the hider and can't get caught")
		print("Type 'back' to return")

		GChoice = input("Games> ").strip().lower()

		if GChoice == "back":
			clear()
			continue

		elif GChoice == "1":
			os.system("cls" if os.name == "nt" else "clear")
			print("What is your name?")
			HSName = input("Name> ")

			os.system("cls" if os.name == "nt" else "clear")
			print("=== Hide & Seek ===")
			print(f"{HSName}, you need to find a hiding spot")
			print("(1) Behind a bush")
			print("(2) Behind a tree")
			print("(3) Behind the seeker")
			print("Type 'back' to quit game and go to home menu")

			HSHiding = input("Hiding Spot> ").strip().lower()

			if HSHiding == "back":
				clear()
				continue

			elif HSHiding == "1":
				os.system("cls" if os.name == "nt" else "clear")
				print("You got found because the bush has holes")
				print("Type 'home' to exit games")

				while input("Lost> ").strip().lower() != "home":
					print("Unknown command. Type 'home'.")

				clear()

			elif HSHiding == "2":
				os.system("cls" if os.name == "nt" else "clear")
				print("You won and got found last!")
				print("Type 'home' to exit games")

				while input("Won> ").strip().lower() != "home":
					print("Unknown command. Type 'home'.")

				clear()

			elif HSHiding == "3":
				os.system("cls" if os.name == "nt" else "clear")
				print("You lost and got found first (why would you even hide THERE???)")
				print("Type 'home' to exit games")

				while input("Lost> ").strip().lower() != "home":
					print("Unknown command. Type 'home'.")

				clear()

			else:
				print("Unknown hiding spot.")
				time.sleep(1.5)
				clear()
			

		else:
			print("Unknown command. Type 'back' or a game number.")
			time.sleep(1.5)
			clear()

	elif cmd in ("settings", "setn"):
		os.system("cls" if os.name == "nt" else "clear")
		print("=== Settings ===")
		print("(1) Light & Dark mode")
		print("Type in a settings number to go to its menu, or type 'back' to go to the main menu")

		Settings = input("Settings> ").strip().lower()

		if Settings == "1":
			os.system("cls" if os.name == "nt" else "clear")
			print("== Light & Dark mode ===")
			print("(1) Light")
			print("(2) Dark")
			print("Type in a settings number to do that command, or type 'back' to go to the main menu")

			Light_Dark = input("Light & Dark mode> ").strip().lower()

			if Light_Dark == "1":
				os.system("cls" if os.name == "nt" else "clear")
				print("3")
				time.sleep(1)
				os.system("cls" if os.name == "nt" else "clear")
				print("2")
				time.sleep(1)
				os.system("cls" if os.name == "nt" else "clear")
				print("1")
				time.sleep(1)
				print("\033[30;47m", end="", flush=True)
				os.system("cls" if os.name == "nt" else "clear")
				print("Adapting BoomerOS... Do Not close the terminal")
				time.sleep(4)

				clear()

			
			elif Light_Dark == "2":
				os.system("cls" if os.name == "nt" else "clear")
				print("3")
				time.sleep(1)
				os.system("cls" if os.name == "nt" else "clear")
				print("2")
				time.sleep(1)
				os.system("cls" if os.name == "nt" else "clear")
				print("1")
				print("\033[37;40m", end="", flush=True)
				os.system("cls" if os.name == "nt" else "clear")
				print("Adapting other menus...")
				time.sleep(4)

				clear()

			
			elif Light_Dark == "back":
				clear()

		
		elif Settings == "back":
			clear()


		
	elif cmd in ("changelog", "chlog"):
			os.system("cls" if os.name == "nt" else "clear")
			print("=== ChangeLog ===")
			print("--- V1.1.0 ---")
			print("-ChangeLog was added")
			print("--------------------")
			print("--- V1.1.1 ---")
			print("-Changed how BoomerOS downloads updates for bug fixes")
			print("-Changed the UI of the ChangeLog very subtly")
			print("-Minor bug fixes")
			print("--------------------")
			print("--- V1.1.2 ---")
			print("-Updater bug fix")
			print("--------------------")
			print("--- V1.1.3 ---")
			print("-ChangeLog bug fixed that wouldnt let people accsess it")
			print("-Minor bug fixes")
			print("--------------------")
			print("--- V1.1.4 ---")
			print("-Changes how you leave the game menu to match up with others")
			print("-Makes the ChangeLog show 'ChangeLog' at the bottom insted of 'games'")
			print("--------------------")
			print("--- V1.1.5 ---")
			print("-Fixed the option 3 bug in the Hide & Seek game")
			print("--------------------")
			print("--- V1.1.6 ---")
			print("-Added Settings")
			print("-Added the Light & Dark mode settings")
			print("--------------------")
			print("--- V1.1.7 ---")
			print("-V1.1.6 bug fixes")
			print("--------------------")
			print("--- V1.1.8 ---")
			print("-Changes how the Help and ChangeLog splits text to be more readable and more easy to seprate text")
			print("--------------------")
			print("--- V1.1.9 ---")
			print("-When ending, dosnt show the home menu now")
			print("--------------------")
			print("--- V1.2.0 ---")
			print("-Made typing shortcuts so you dont have to type the whole thing (see the help meu to see the new shortcuts)")
			print("-Added the help command to the help menu")
			print("--------------------")
			print("--- V1.2.1 ---")
			print("-Fixed (hopefully) the restart command on some devices")
			print("--------------------")
			print("--- V1.2.2 ---")
			print("-Fixed restart command back to its original command")
			print("--------------------")
			print("--- V1.2.3 ---")
			print("-Fixed spacing on ChangeLog for V1.2.1 and V1.2.2")
			print("--------------------")
			print("--- V1.2.4 ---")
			print("-Changed the speed and timing for changing the theme")
			print("--------------------")
			print("Type 'back' to exit ChangeLog")
	
			while input("ChangeLog> ").strip().lower() != "back":
				print("Unknown command. Type 'back'.")
	
			clear()
		
	elif cmd in ("clear", "cls"):
		clear()

	else:
		print("Didn't understand that command.")
