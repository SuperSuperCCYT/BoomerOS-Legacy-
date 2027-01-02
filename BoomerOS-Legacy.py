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

VERSION = "1.3.4"
RUNNING_CODE = Path(__file__).resolve().read_bytes()

import hashlib
import json

UPDATE_AVAILABLE = False

try:
	url = "https://api.github.com/repos/SuperSuperCCYT/BoomerOS-Legacy/git/trees/main"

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

	print(f"BoomerOS V{VERSION} (Legacy)" + (" (An update is available!)" if UPDATE_AVAILABLE else ""))
	print("This project is so small, it could fit into a floppy disk!... If the floppy disk knows Python!")
	print("Type 'help' for a list of commands")


def restart():
	os.execv(sys.executable, [sys.executable] + sys.argv)


def update_boomeros():
	os.system("cls" if os.name == "nt" else "clear")

	print("Checking for updates...")

	url = "https://raw.githubusercontent.com/SuperSuperCCYT/BoomerOS-Legacy/refs/heads/main/BoomerOS-Legacy.py"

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
		print("-'changelog'/'chlog': Shows you what has been added or changed with each version (oldest is when the ChangeLog was added)")
		print("-'settings'/'setn': Brings you to settings")
		print("Type 'back' to return")

		while input("Help> ").strip().lower() != "back":
			print("Unknown command. Type 'back'.")

		clear()

	elif cmd in ("update", "upd"):
		update_boomeros()

	elif cmd == "end":
		os.system("cls" if os.name == "nt" else "clear")
		print("Closing out BoomerOS...")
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
			print("(1) Fishing Frendzy")
			print("(2) True or False")
			print("Type 'back' to return")
	
			GChoice = input("Games> ").strip().lower()
	
			if GChoice == "back":
				clear()
				continue
	
			elif GChoice == "1":
				os.system("cls" if os.name == "nt" else "clear")
				print("Loading 'Fishing Frenzy'...")
	
				import random
	
				os.system("cls" if os.name == "nt" else "clear")
				print("Fishing Frenzy V1.0.2")
				print("Press any button to start")
	
				if sys.platform.startswith("win"):
					import msvcrt
					msvcrt.getch()
				else:
					input()
	
				def GameFishingFrenzy():
					total_fish = 0  # Keeps track of all fish caught
	
					while True:
						os.system("cls" if os.name == "nt" else "clear")
						print(f"Total fish caught: {total_fish}")
						print("Waiting for fish...")
						time.sleep(2)
	
						os.system("cls" if os.name == "nt" else "clear")
						print("Fish found, press ENTER to attempt to get it!")
						input()
	
						chance = random.randint(1, 2)
	
						if chance == 1:
							total_fish += 1
							os.system("cls" if os.name == "nt" else "clear")
							print("You caught a fish!")
							time.sleep(2)
						else:
							os.system("cls" if os.name == "nt" else "clear")
							print("The fish got away, you're kinda clumsy I guess")
							time.sleep(2)
	
						print(f"Total fish caught: {total_fish}")
						play_again = input("\nPress ENTER to play again, press Q to end: ")
						if play_again.lower() == "q":
							print("Game Simulation Ended, returing to BoomerOS...")
							time.sleep(3)
							restart()
	
				GameFishingFrenzy()

			elif GChoice == "2":
				
				os.system("cls" if os.name == "nt" else "clear")
				print("Loading 'True or False'...")
				
				import os
				import time
				import random
				
				time.sleep(1)
				
				def GameTrueorFalse():
				    os.system("cls" if os.name == "nt" else "clear")
				
				    print("Think of a fact you want to know, and type in a random number!")
				    print("Caution: DO NOT take this for real fact or advice, search it up for real answers, this is just a game")
				
				    time.sleep(3)
				    print("(Larger numbers could result in a longer wait)")
				
				    GameTrueorFalseNumber = input("TOF Number> ").strip()
				
				    times = int(GameTrueorFalseNumber)
				    variable = random.randint(1, 2)
				
				    for i in range(times):
				        if variable == 1:
				            print(f"Fact is true\n{times - i - 1}")
				            variable = 2
				
				        elif variable == 2:
				            print(f"Fact is false\n{times - i - 1}")
				            variable = 1
				
				    time.sleep(2)
				
				    if variable == 2:
				        print("Final result: TRUE")
				    else:
				        print("Final result: FALSE")
				
				    time.sleep(2)
				    print("You can read the lists, then press ENTER to return to menu")
				    input()
				
				
				while True:
				    os.system("cls" if os.name == "nt" else "clear")
				    print("True or False")
				    print("Press ENTER to start")
				    print("Type Q to quit")
				
				    start = input("> ").strip().lower()
				
				    if start == "q":
				        break
				
				    GameTrueorFalse()
				
				os.system("cls" if os.name == "nt" else "clear")
				print("Simulation ended, returning to BoomerOS...")
				time.sleep(2)
				restart()

	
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
				time.sleep(1)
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
		print("- - - - - - - - - - - - - -")
		print("What version do you want?")
		print("--------------------")
		print("(1) --- V1.X.X --- (3 Versions) (CURRENT)")
		print("--------------------")
		print("Type a number to see its version history, or type 'back' to exit")
		ChangeLogVX = input("ChangeLog> ").strip().lower()

		if ChangeLogVX == "back":
			clear()
		elif ChangeLogVX == "1":
			os.system("cls" if os.name == "nt" else "clear")
			print("What version inside V1.X.X do you want?")
			print("--------------------")
			print("(1) --- V1.1.X --- (10 Versions)")
			print("--------------------")
			print("(2) --- V1.2.X --- (10 Versions)")
			print("--------------------")
			print("(3) --- V1.3.X --- (5 Versions) (CURRENT)")
			print("--------------------")
			print("Type a number to see its version history, or type 'back' to exit")
			ChangeLogV1 = input("ChangeLogV1.X.X> ").strip().lower()

			if ChangeLogV1 == "back":
				clear()
			elif ChangeLogV1 == "1":
				os.system("cls" if os.name == "nt" else "clear")
				print("=== V1.1.X ===")
				print("- - - - - - - - - - - - - -")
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
				print("Type 'back' to exit the ChangeLog")

				while input("ChangeLog V1.1.X> ").strip().lower() != "back":
					print("Unknown command. Type 'back'.")

				clear()
			elif ChangeLogV1 == "2":
				os.system("cls" if os.name == "nt" else "clear")
				print("=== V1.2.X ===")
				print("- - - - - - - - - - - - - -")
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
				print("--- V1.2.5 ---")
				print("-Replaced Hide & Seek with one of my real games, Fishing Frenzy")
				print("--------------------")
				print("--- V1.2.6 ---")
				print("-Changed capitalization in the help menu")
				print("-Fixed spelling in the spelling in the ChangeLog")
				print("--------------------")
				print("--- V1.2.7 ---")
				print("-Added a new game, 'True or False', you put in a number, and it randomly desides if the fact is true or false")
				print("--------------------")
				print("--- V1.2.8 ---")
				print("-Changed how the ending text looks")
				print("-Changed how you use the ChangeLog")
				print("--------------------")
				print("--- V1.2.9 ---")
				print("-Made changing to dark mode the same countdown as light mode to get them the same")
				print("--------------------")
				print("Type 'back' to exit the ChangeLog")

				while input("ChangeLog V1.2.X> ").strip().lower() != "back":
					print("Unknown command. Type 'back'.")

				clear()
			elif ChangeLogV1 == "3":
				os.system("cls" if os.name == "nt" else "clear")
				print("=== V1.3.X ===")
				print("- - - - - - - - - - - - - -")
				print("--- V1.3.0 ---")
				print("-Made spacing between the version title and the first version in it")
				print("--------------------")
				print("--- V1.3.1 ---")
				print("-Fixed the bug where the V1.3.X wasn't showing up as a version option in the V1.X.X option menu")
				print("--------------------")
				print("--- V1.3.2 ---")
				print("-Changed where the '(CURRENT)' text shows in the ChangeLog")
				print("--------------------")
				print("--- V1.3.3 ---")
				print("-Updated the URL for the update checker and downloader")
				print("--------------------")
				print("--- V1.3.4 --- (CURRENT)")
				print("-ChangeLog shows how many versions are in the menus")
				print("--------------------")
				print("Type 'back' to exit the ChangeLog")

				while input("ChangeLog V1.3.X> ").strip().lower() != "back":
					print("Unknown command. Type 'back'.")

				clear()

			
			else:
				print("Unknown command. Type 'back' or a version number.")
				time.sleep(1.5)
				clear()
		else:
			print("Unknown command. Type 'back' or a version number.")
			time.sleep(1.5)
			clear()
		
	elif cmd in ("clear", "cls"):
		clear()

	else:
		print("Didn't understand that command.")
