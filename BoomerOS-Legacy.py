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

VERSION = "1.0.8"
RUNNING_CODE = Path(__file__).resolve().read_bytes()


def clear():
	os.system("cls" if os.name == "nt" else "clear")
	
	print(f"BoomerOS V{VERSION} (Legacy)")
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
			os.system("cls" if os.name == "nt" else "clear")
			raise ValueError("Downloaded file is empty.")
			time.sleep(3)
			clear()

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
		os.execv(sys.executable, [sys.executable] + sys.argv)

	except (OSError, SyntaxError, ValueError) as error:
		print("Update failed:", error)
		time.sleep(3)
		clear()


clear()

while True:
	cmd = input("BoomerOS> ").strip().lower()

	if cmd == "help":
		os.system("cls" if os.name == "nt" else "clear")
		print("=== Help ===")
		print("end: Stops BoomerOS")
		print("update: Checks for updates")
		print("restart: Restarts BoomerOS")
		print("clear: Clears the terminal")
		print("games: Takes you to the game hub to play games")
		print("Type 'back' to return")

		while input("Help> ").strip().lower() != "back":
			print("Unknown command. Type 'back'.")

		clear()

	elif cmd == "update":
		update_boomeros()

	elif cmd == "end":
		os.system("cls" if os.name == "nt" else "clear")
		print("Ending...")
		time.sleep(2)
		clear()
		print("BoomerOS stopped")
		sys.exit()

	elif cmd == "restart":
		os.system("cls" if os.name == "nt" else "clear")
		print("Restarting...")
		restart()
		
	elif cmd == "games":
		os.system("cls" if os.name == "nt" else "clear")
		print("=== Games ===")
		print("(1) Hide & Seek: You are the hider and cant get caught")
		print("Type 'back' to return")
		
		GChoise = input("Games> ").strip().lower()
		
		if GChoice == "back":
                break
            elif GChoice == "1":
				os.system("cls" if os.name == "nt" else "clear")
				print("What is your name?")
				H&SNamme == input("Name> ")

				os.system("cls" if os.name == "nt" else "clear")
				print("=== Hide & Seek ===")
				print(f"{H&SName}, you need to find a hiding spot")
				print("(1) Behind a bush")
				print("(2) Behind a tree")
				print("(3) Behind the seeker")
				print("Type 'exit' to quit game and go to home menu")

				H&SHiding = input("Hiding Spot> ").strip().lower()

				if H&SHiding == "exit":
                	break

				elif H&SHiding == "1":
					os.system("cls" if os.name == "nt" else "clear")
					print("You got found beacuse the bush has holes")
					print("Type 'home' to exit games")

					while input("Lost> ").strip().lower() != "home":
						print("Unknown command. Type 'back'.")

					clear()

				elif H&SHiding == "2: 
					os.system("cls" if os.name == "nt" else "clear")
					print("You won and got found last!")
					print("Type 'home' to exit games")

					while input("Won> ").strip().lower() != "home":
						print("Unknown command. Type 'back'.")

					clear()

				elif H&SHiding == "2: 
						os.system("cls" if os.name == "nt" else "clear")
						print("You won and got found last!")
						print("Type 'home' to exit games")
	
						while input("Lost> ").strip().lower() != "home":
							print("Unknown command. Type 'back'.")
	
						clear()	

    
    		else:
                print("Unknown command. Type 'back' or a game number.")
                time.sleep(1.5)
        clear()
	
	
	elif cmd == "clear":
		clear()

	else:
		print("Didn't understand that command.")
