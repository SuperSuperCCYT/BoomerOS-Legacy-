# BoomerOS (Legacy)
# Original Creator: FishFeel Studios/SuperSuperCCYT
# Copyright (c) 2026/2027 FishFeel Studios/SuperSuperCCYT
# Licensed under the zlib License.
# See LICENSE for details.

import ast
import ctypes
import json
import os
import re
import shutil
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

VERSION = "1.1.6"
THEME_FILE = Path(__file__).resolve().with_name("boomer_theme.json")
UPDATE_URL = "https://raw.githubusercontent.com/SuperSuperCCYT/BoomerOS-Legacy-/refs/heads/main/BoomerOS-Legacy.py"
UPDATE_AVAILABLE = False
ACTIVE_THEME = "dark"
ANSI_READY = False


def enable_ansi():
    global ANSI_READY
    if not sys.stdout.isatty():
        return
    if os.name != "nt":
        ANSI_READY = True
        return
    try:
        from ctypes import wintypes
        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.GetStdHandle.argtypes = [wintypes.DWORD]
        kernel.GetStdHandle.restype = wintypes.HANDLE
        kernel.GetConsoleMode.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
        kernel.SetConsoleMode.argtypes = [wintypes.HANDLE, wintypes.DWORD]
        handle = kernel.GetStdHandle(-11 & 0xffffffff)
        mode = wintypes.DWORD()
        if kernel.GetConsoleMode(handle, ctypes.byref(mode)):
            ANSI_READY = bool(kernel.SetConsoleMode(handle, mode.value | 4))
    except (AttributeError, OSError):
        pass


def clear_screen():
    if ANSI_READY:
        print("\033[2J\033[H", end="", flush=True)
    elif sys.stdout.isatty():
        os.system("cls" if os.name == "nt" else "clear")


def apply_theme(theme):
    global ACTIVE_THEME
    ACTIVE_THEME = theme
    if ANSI_READY:
        print("\033[30;47m" if theme == "light" else "\033[37;40m", end="", flush=True)


def load_theme():
    try:
        settings = json.loads(THEME_FILE.read_text(encoding="utf-8"))
        theme = settings.get("theme", "dark")
    except (OSError, ValueError, AttributeError):
        theme = "dark"
    apply_theme(theme if theme in ("light", "dark") else "dark")


def save_theme(theme):
    # Write in the same folder, then replace the settings file.
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                                         dir=THEME_FILE.parent, delete=False) as file:
            temp = Path(file.name)
            json.dump({"theme": theme}, file)
        os.replace(temp, THEME_FILE)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)
    apply_theme(theme)


def version_tuple(version):
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Expected a version like 1.1.6.")
    return tuple(map(int, version.split(".")))


def fetch_update():
    request = urllib.request.Request(UPDATE_URL, headers={"User-Agent": "BoomerOS-Legacy-Updater/1.0"})
    with urllib.request.urlopen(request, timeout=5) as response:
        data = response.read(1_000_001)
    if not data.strip() or len(data) > 1_000_000:
        raise ValueError("Unexpected update size.")
    compile(data, "BoomerOS-Legacy.py", "exec")
    tree = ast.parse(data)
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "VERSION" for t in node.targets):
            if isinstance(node.value, ast.Constant):
                version_tuple(node.value.value)
                return data, node.value.value
    raise ValueError("Update has no valid VERSION.")


def check_updates():
    global UPDATE_AVAILABLE
    try:
        _, remote_version = fetch_update()
        UPDATE_AVAILABLE = version_tuple(remote_version) > version_tuple(VERSION)
    except (OSError, ValueError, SyntaxError):
        UPDATE_AVAILABLE = False


def clear():
	clear_screen()

	print(f"BoomerOS V{VERSION} (Legacy)" + (" (An update is available!)" if UPDATE_AVAILABLE else ""))
	print("This project is so small, it could fit into a floppy disk!... If the floppy disk knows Python!")
	print("Type 'help' for a list of commands")


def restart():
	os.execv(sys.executable, [sys.executable] + sys.argv)


def update_boomeros():
    clear_screen()
    print("Checking for updates...")
    try:
        newest, remote_version = fetch_update()
        if version_tuple(remote_version) <= version_tuple(VERSION):
            print("No newer version available.")
            return
        print(f"Version {remote_version} is available.")
        print("Updating replaces this script. A .bak backup will be kept.")
        if input("Install? (Y/N)> ").strip().lower() != "y":
            print("Update canceled.")
            return
        file = Path(__file__).resolve()
        shutil.copy2(file, str(file) + ".bak")
        temp = None
        try:
            with tempfile.NamedTemporaryFile(dir=file.parent, delete=False) as out:
                temp = Path(out.name)
                out.write(newest)
            os.replace(temp, file)
        finally:
            if temp is not None:
                temp.unlink(missing_ok=True)
        print("Update installed! Restarting...")
        time.sleep(3)
        restart()
    except (OSError, SyntaxError, ValueError) as error:
        print("Update failed:", error)


def main():
	enable_ansi()
	load_theme()
	if os.environ.get("BOOMEROS_OFFLINE") != "1":
		check_updates()
	clear()

	while True:
		cmd = input("BoomerOS> ").strip().lower()

		if cmd == "help":
			clear_screen()
			print("=== Help ===")
			print("end: Stops BoomerOS")
			print("update: Checks for updates")
			print("restart: Restarts BoomerOS")
			print("clear: Clears the terminal")
			print("games: Takes you to the game hub to play games")
			print("changelog: Shows you what has been added or changed with each version (oldest is when the changelog was added)")
			print("settings: Brings you to settings")
			print("Type 'back' to return")

			while input("Help> ").strip().lower() != "back":
				print("Unknown command. Type 'back'.")

			clear()

		elif cmd == "update":
			update_boomeros()

		elif cmd == "end":
			clear_screen()
			print("Ending...")
			time.sleep(2)
			clear()
			print("BoomerOS stopped")
			sys.exit()

		elif cmd == "restart":
			clear_screen()
			print("Restarting...")
			restart()

		elif cmd == "games":
			clear_screen()
			print("=== Games ===")
			print("(1) Hide & Seek: You are the hider and can't get caught")
			print("Type 'back' to return")

			GChoice = input("Games> ").strip().lower()

			if GChoice == "back":
				clear()
				continue

			elif GChoice == "1":
				clear_screen()
				print("What is your name?")
				HSName = input("Name> ")

				clear_screen()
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
					clear_screen()
					print("You got found because the bush has holes")
					print("Type 'home' to exit games")

					while input("Lost> ").strip().lower() != "home":
						print("Unknown command. Type 'home'.")

					clear()

				elif HSHiding == "2":
					clear_screen()
					print("You won and got found last!")
					print("Type 'home' to exit games")

					while input("Won> ").strip().lower() != "home":
						print("Unknown command. Type 'home'.")

					clear()

				elif HSHiding == "3":
					clear_screen()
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

		elif cmd == "settings":
			clear_screen()
			print("=== Settings ===")
			print("(1) Light & Dark mode")
			print("Type 1 to open, or back to return.")
			settings = input("Settings> ").strip().lower()
			
			if settings == "1":
				clear_screen()
				print("=== Light & Dark mode ===")
				print("(1) Light")
				print("(2) Dark")
				print("Type back to return.")
				choice = input("Light & Dark mode> ").strip().lower()
				
				if choice in ("1", "2"):
					theme = "light" if choice == "1" else "dark"
					try:
						save_theme(theme)
						clear()
					except OSError as error:
						print("Could not save theme:", error)
				elif choice == "back":
					clear()
				else:
					print("Unknown choice.")
			elif settings == "back":
				clear()
			else:
				print("Unknown settings choice.")

		elif cmd == "changelog":
				clear_screen()
				print("=== ChangeLog ===")
				print("--- V1.1.0 ---")
				print("ChangeLog was added")
				print("--------------------")
				print("--- V1.1.1 ---")
				print("Changed how BoomerOS downloads updates for bug fixes")
				print("Changed the UI of the ChangeLog very subtly")
				print("Minor bug fixes")
				print("--------------------")
				print("--- V1.1.2 ---")
				print("Updater bug fix")
				print("--------------------")
				print("--- V1.1.3 ---")
				print("ChangeLog bug fixed that wouldnt let people accsess it")
				print("Minor bug fixes")
				print("--------------------")
				print("--- V1.1.4 ---")
				print("Changes how you leave the game menu to match up with others")
				print("Makes the ChangeLog show 'ChangeLog' at the bottom insted of 'games'")
				print("--------------------")
				print("--- V1.1.5 ---")
				print("Fixed the option 3 bug in the Hide & Seek game")
				print("--------------------")
				print("--- V1.1.6 ---")
				print("Added Settings")
				print("Added the Light & Dark mode settings")
				print("--------------------")
				print("Type 'back' to exit ChangeLog")
	
				while input("ChangeLog> ").strip().lower() != "back":
						print("Unknown command. Type 'back'.")
	
				clear()
		
		elif cmd == "clear":
			clear()

		else:
			print("Didn't understand that command.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBoomerOS stopped.")
    finally:
        if ANSI_READY:
            print("\033[0m", end="", flush=True)
