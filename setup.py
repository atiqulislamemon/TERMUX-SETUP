import os
import sys
import time

# Function to print text with a typing effect
def slow_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)

def clear_screen():
    os.system("clear")

clear_screen()
print("\n\n\n")

slow_print("        system loading......")

print("\n\n\n")
time.sleep(2)
clear_screen()
print("\n\n")

slow_print("        \033[1;32msuccessfully loaded\n", delay=0.05)

name = input("        \033[1;34mEnter your name: \033[0m")
slow_print(f"       \033[1;33mHello \033[1;32m{name}, \033[1;33mwelcome to my new tools..")

print("\n\n")
time.sleep(2)
clear_screen()
print("""\033[1;36m

███████╗███╗░░░███╗░█████╗░███╗░░██╗
██╔════╝████╗░████║██╔══██╗████╗░██║
█████╗░░██╔████╔██║██║░░██║██╔██╗██║
██╔══╝░░██║╚██╔╝██║██║░░██║██║╚████║
███████╗██║░╚═╝░██║╚█████╔╝██║░╚███║
╚══════╝╚═╝░░░░░╚═╝░╚════╝░╚═╝░░╚══╝
\033[1;33m===================================
\033[1;32mowner      : Atiqul Islam Emon
\033[1;32mFacebook   : atiqulislam8
\033[1;32mWhatsApp   : +1854442-0106
\033[1;33m===================================\033[0m
""")
# Ask the user if they want to start the setup
slow_print("\033[1;36mDo you want to start the Termux setup? (y/n):\033[0m")
choice = input()

if choice.lower() == 'y':
    slow_print("\033[1;36mStarting Termux setup...\033[0m")
    
    # --- System Update and Storage Setup ---
    slow_print("\n\033[1;36m--- Updating and upgrading the system ---\033[0m")
    os.system("pkg update -y && pkg upgrade -y")
    
    slow_print("\n\033[1;36m--- Setting up storage access ---\033[0m")
    os.system("termux-setup-storage")

    # --- Core Packages Installation ---
    slow_print("\n\033[1;36m--- Installing core development tools ---\033[0m")
    # Install essential packages for a typical Termux environment
    os.system("pkg install git python python2 bash nano curl wget openssh zip unzip -y")
    
    # --- Python and Pip Setup ---
    slow_print("\n\033[1;36m--- Installing Python packages (pip) ---\033[0m")
    # Install pip for both Python 2 and Python 3
    os.system("pkg install pip -y && pkg install pip2 -y")
    
    # Install some common Python libraries
    os.system("pip install requests rich bs4 futures")
    os.system("pip2 install requests mechanize bs4 futures")

    # --- Additional Tools Installation ---
    slow_print("\n\033[1;36m--- Installing additional tools ---\033[0m")
    # Install other useful tools
    os.system("pkg install ruby php tsu sudo -y")
    
    # Install a cool Ruby gem for a final touch
    slow_print("\n\033[1;36m--- Installing lolcat gem ---\033[0m")
    os.system("gem install lolcat")
    
    slow_print("\nTermux setup is complete! Enjoy your new environment.")
    
elif choice.lower() == 'n':
    slow_print("\033[1;31mTermux setup terminated.\033[0m")

else:
    slow_print("\033[1;31mInvalid input. Please run the script again and enter 'y' or 'n'.\033[0m")

