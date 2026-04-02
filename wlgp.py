import os
import sys
import time
import random
import string
from datetime import datetime

# -----------------------------
# COLORS
# -----------------------------
RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

# -----------------------------
# TYPING EFFECT
# -----------------------------
def type_text(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def animate_text(text, delay=0.05):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# -----------------------------
# ANIMATIONS
# -----------------------------
def loading_bar(duration=2, bar_length=30):
    for i in range(bar_length + 1):
        percent = i / bar_length
        sys.stdout.write(f"\r{CYAN}[{'='*i}{' '*(bar_length-i)}] {percent*100:.0f}%{RESET}")
        sys.stdout.flush()
        time.sleep(duration / bar_length)
    print()

def hacker_animation(duration=2):
    chars = "/—\\|"
    end_time = time.time() + duration
    while time.time() < end_time:
        for c in chars:
            sys.stdout.write(f"\r{YELLOW}Hacking modules {c}{RESET}")
            sys.stdout.flush()
            time.sleep(0.1)
    print("\r", end="")

# -----------------------------
# STARTUP
# -----------------------------
def startup():
    os.system("clear")

    animate_text(f"{YELLOW}Welcome to CYBER X TOOL{RESET}", 0.05)
    animate_text("Initializing system...", 0.04)

    loading_bar(2)
    hacker_animation(2)

    type_text(f"{GREEN}[+] Loading modules...{RESET}")
    loading_bar(2)

    type_text(f"{GREEN}[+] Preparing engine...{RESET}")
    loading_bar(2)

    hacker_animation(2)

    type_text(f"{GREEN}[✔] System Ready{RESET}\n")

# -----------------------------
# BANNERS (MERGED)
# -----------------------------
def show_banner():
    big_banner = f"""
{RED}██╗    ██╗ ██████╗ ██████╗ ██████╗ ██╗     ██╗███████╗████████╗
██║    ██║██╔═══██╗██╔══██╗██╔══██╗██║     ██║██╔════╝╚══██╔══╝
██║ █╗ ██║██║   ██║██████╔╝██║  ██║██║     ██║███████╗   ██║   
██║███╗██║██║   ██║██╔══██╗██║  ██║██║     ██║╚════██║   ██║   
╚███╔███╔╝╚██████╔╝██║  ██║██████╔╝███████╗██║███████║   ██║   
 ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝╚══════╝   ╚═╝   {RESET}

{CYAN} ██████╗ ███████╗███╗   ██╗███████╗██████╗  █████╗ ████████╗ ██████╗ ██████╗ 
██╔════╝ ██╔════╝████╗  ██║██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔═══██╗██╔══██╗
██║  ███╗█████╗  ██╔██╗ ██║█████╗  ██████╔╝███████║   ██║   ██║   ██║██████╔╝
██║   ██║██╔══╝  ██║╚██╗██║██╔══╝  ██╔══██╗██╔══██║   ██║   ██║   ██║██╔══██╗
╚██████╔╝███████╗██║ ╚████║███████╗██║  ██║██║  ██║   ██║   ╚██████╔╝██║  ██║
 ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝{RESET}

{YELLOW}                 ⚡ CYBER X TEAM ⚡  
           🚀 Ultimate Kali Wordlist Generator 🚀{RESET}
"""

    small_banner = f"""
{GREEN}╔═════════════════════════════╗
{GREEN}║        {CYAN}KALI TOOLS v1.0{GREEN}      ║
{GREEN}║   Developed by CYBER X TEAM ║
{GREEN}╚═════════════════════════════╝
⚡ Ready to hack, test, and learn ⚡{RESET}
"""

    print(big_banner)
    print(small_banner)

# -----------------------------
# PROGRESS BAR (FIXED)
# -----------------------------
def progress(count, total, start):
    percent = count / total
    elapsed = time.time() - start
    speed = count / elapsed if elapsed > 0 else 0
    eta = (total - count) / speed if speed > 0 else 0

    bar_len = 30
    filled = int(bar_len * percent)
    bar = "█"*filled + "-"*(bar_len-filled)

    sys.stdout.write(f"\r{GREEN}[{bar}] {percent*100:.2f}% | {count}/{total} | ⚡ {speed:.0f}/s | ETA {eta:.1f}s{RESET}")
    sys.stdout.flush()

# -----------------------------
# PASSWORD GENERATOR
# -----------------------------
def generate_random(chars, min_len=8, max_len=14):
    length = random.randint(min_len, max_len)
    return ''.join(random.choice(chars) for _ in range(length))

# -----------------------------
# START FLOW
# -----------------------------
startup()
show_banner()

print(f"{CYAN}1) Manual Mode\n2) Auto Mode{RESET}")
choice = input("Select option: ")

if choice == "1":
    print(f"{YELLOW}\n--- Enter Details ---{RESET}")
    name = input("Name: ")
    username = input("Username: ")
    dob = input("DOB: ")
    fav = input("Favorite word: ")
    base = name + username + dob + fav

    use_symbols = input("Use symbols? (y/n): ").lower() == "y"
    use_upper = input("Use uppercase? (y/n): ").lower() == "y"

    chars = string.ascii_lowercase + string.digits
    if use_upper:
        chars += string.ascii_uppercase
    if use_symbols:
        chars += string.punctuation

elif choice == "2":
    base = ""
    chars = string.ascii_letters + string.digits + string.punctuation

else:
    print("Invalid option")
    exit()

# -----------------------------
# FILE SETUP
# -----------------------------
folder = "Ultra_Wordlists"
os.makedirs(folder, exist_ok=True)

file_name = input(f"{CYAN}Enter file name: {RESET}")
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
file_path = os.path.join(folder, f"{file_name}_{timestamp}.txt")

TOTAL = 100_000_000_000
BATCH_SIZE = 1000
count = 0
start_time = time.time()

print(f"{YELLOW}[~] Generating approx 100M passwords...{RESET}")
print(f"{CYAN}[📂] {file_path}{RESET}\n")

# -----------------------------
# GENERATION LOOP
# -----------------------------
with open(file_path, "w") as f:
    try:
        while count < TOTAL:
            batch = []

            for _ in range(BATCH_SIZE):
                if count >= TOTAL:
                    break

                if base and random.random() < 0.3:
                    pwd = base[:5] + generate_random(chars)
                else:
                    pwd = generate_random(chars)

                batch.append(pwd + "\n")
                count += 1

            f.writelines(batch)

            sys.stdout.write("\033[F")
            progress(count, TOTAL, start_time)

    except KeyboardInterrupt:
        print(f"\n{RED}[!] Stopped manually{RESET}")

# -----------------------------
# DONE
# -----------------------------
print(f"\n\n{GREEN}[✔] Completed{RESET}")
print(f"{CYAN}[🔢 Total passwords: {count}{RESET}")
print(f"{CYAN}[📁 Saved in: {file_path}{RESET}")
