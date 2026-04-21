#!/usr/bin/env python3

import os
import sys
import time
import subprocess
import shutil

# ================================================================
#   EKO FLASH PRO v2.0  —  Ahmed AKRO 🐼
# ================================================================

# --- Color Palette ---
RED='\033[1;31m'
GREEN='\033[1;32m'
YELLOW='\033[1;33m'
BLUE='\033[1;34m'
PURPLE='\033[1;35m'
MAGENTA='\033[1;35m'
CYAN='\033[1;36m'
WHITE='\033[1;37m'
GOLD='\033[0;33m'
RESET='\033[0m'
BOLD='\033[1m'
DIM='\033[2m'

# AKRO
DOWNLOADS = os.path.expanduser("~/Downloads")
PICTURES = os.path.expanduser("~/Pictures")

# ================================================================
#   UI Functions
# ================================================================

def clear_screen():
    os.system('clear')
    print(f"{PURPLE}", end="")
    print("  ███████╗██╗  ██╗ ██████╗     ███████╗██╗      █████╗ ███████╗██╗  ██╗")
    print("  ██╔════╝██║ ██╔╝██╔═══██╗    ██╔════╝██║     ██╔══██╗██╔════╝██║  ██║")
    print("  █████╗  █████╔╝ ██║   ██║    █████╗  ██║     ███████║███████╗███████║")
    print("  ██╔══╝  ██╔═██╗ ██║   ██║    ██╔══╝  ██║     ██╔══██║╚════██║██╔══██║")
    print("  ███████╗██║  ██╗╚██████╔╝    ██║     ███████╗██║  ██║███████║██║  ██║")
    print(f"  ╚══════╝╚═╝  ╚═╝ ╚═════╝     ╚═╝     ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝{RESET}")
    print(f"{GOLD}                         ✨  P R O  v 2 . 0  ✨{RESET}")
    print(f"{PURPLE}  ══════════════════════════════════════════════════════════════{RESET}")

def print_footer():
    print(f"\n{PURPLE}  ══════════════════════════════════════════════════════════════{RESET}")
    print(f"  {GOLD}👤 Developed by :{WHITE}        🐼  AKRO  🐼 {RESET}")  
    print(f"  {GOLD}🛠  Tested by    :{WHITE}          ⚡️ 🐼 ⚡️{RESET}")
    print(f"  {GOLD}⚡ Powered by   :{PURPLE}         🐼 EKO 🐼 {RESET}")
    print(f"{PURPLE}  ══════════════════════════════════════════════════════════════{RESET}")

# ================================================================
#   Helper Functions
# ================================================================

def confirm(msg):
    print(f"\n  {RED}⚠️  WARNING: {WHITE}{msg}{RESET}")
    confirm_input = input(f"  {YELLOW}Type 'yes' to confirm: {WHITE}")
    print(f"{RESET}", end="")
    return confirm_input == "yes"

def check_file(filepath):
    if not os.path.isfile(filepath):
        print(f"  {RED}❌ File not found: {WHITE}{filepath}{RESET}")
        return False
    print(f"  {GREEN}✅ File found: {WHITE}{os.path.basename(filepath)}{RESET}")
    return True

def pause():
    input(f"\n  {DIM}Press [Enter] to continue...{RESET}")

def _flash(part, file_path=None):
    if file_path is None:
        file_path = f"{DOWNLOADS}/{part}.img"
    print(f"\n  {CYAN}⚡ Flashing {GOLD}{part}{CYAN}...{RESET}")
    if not check_file(file_path):
        return False
    
    if os.system(f"fastboot flash {part} {file_path}") == 0:
        print(f"  {GREEN}✅ {part} flashed successfully!{RESET}")
    else:
        print(f"  {RED}❌ Failed to flash {part}!{RESET}")

def _flash_disabled(part, file_path=None):
    if file_path is None:
        file_path = f"{DOWNLOADS}/{part}.img"
    print(f"\n  {YELLOW}⚡ Flashing {GOLD}{part}{YELLOW} (verity/verification DISABLED)...{RESET}")
    if not check_file(file_path):
        return False
    
    if os.system(f"fastboot --disable-verity --disable-verification flash {part} {file_path}") == 0:
        print(f"  {GREEN}✅ {part} (disabled) flashed successfully!{RESET}")
    else:
        print(f"  {RED}❌ Failed to flash {part}!{RESET}")

# ================================================================
#   Auto Dependency Checker & Installer
# ================================================================

def auto_check_tools():
    clear_screen()
    print(f"\n  {CYAN}🔄 Checking system requirements...{RESET}\n")

    os.makedirs(DOWNLOADS, exist_ok=True)
    os.makedirs(PICTURES, exist_ok=True)

    missing = 0

    if not shutil.which("adb"):
        print(f"  {RED}❌ adb not found{RESET}")
        missing = 1
    else:
        print(f"  {GREEN}✅ adb found{RESET}")

    if not shutil.which("fastboot"):
        print(f"  {RED}❌ fastboot not found{RESET}")
        missing = 1
    else:
        print(f"  {GREEN}✅ fastboot found{RESET}")

    if missing == 1:
        print(f"\n  {YELLOW}⚠️  Some tools are missing. Installing automatically...{RESET}")
        install_requirements()
    else:
        print(f"\n  {GREEN}✅ All tools are ready!{RESET}")
        time.sleep(1)

# ================================================================
#   ADB Functions
# ================================================================

def checking_adb():
    print(f"\n  {WHITE}🔍 Checking ADB Devices...{RESET}")
    os.system("adb devices")

def checking_fastboot():
    print(f"\n  {WHITE}🔍 Checking Fastboot Devices...{RESET}")
    os.system("fastboot devices")

def device_info():
    print(f"\n  {CYAN}📱 Getting Device Information via ADB...{RESET}\n")
    def get_prop(prop):
        val = subprocess.getoutput(f"adb shell getprop {prop}").strip()
        return val if val else "N/A"
    
    # تصحيح خطأ الـ Backslash عبر سحب المتغير أولاً
    serial_no = subprocess.getoutput("adb get-serialno 2>/dev/null").strip()
    
    print(f"  {GOLD}Brand    :{WHITE} {get_prop('ro.product.brand')}{RESET}")
    print(f"  {GOLD}Model    :{WHITE} {get_prop('ro.product.model')}{RESET}")
    print(f"  {GOLD}Android  :{WHITE} {get_prop('ro.build.version.release')}{RESET}")
    print(f"  {GOLD}SDK      :{WHITE} {get_prop('ro.build.version.sdk')}{RESET}")
    print(f"  {GOLD}Serial   :{WHITE} {serial_no}{RESET}")
    print(f"  {GOLD}Codename :{WHITE} {get_prop('ro.product.device')}{RESET}")
    print(f"  {GOLD}CPU ABI  :{WHITE} {get_prop('ro.product.cpu.abi')}{RESET}")
    print(f"  {GOLD}Build    :{WHITE} {get_prop('ro.build.display.id')}{RESET}")

def fastboot_info():
    print(f"\n  {CYAN}📱 Getting Fastboot Device Info...{RESET}\n")
    vars_list = ["product", "version", "serialno", "secure", "unlocked", "variant", "battery-voltage", "partition-type:system", "partition-type:userdata"]
    for v in vars_list:
        val = subprocess.getoutput(f"fastboot getvar {v} 2>&1 | grep {v} | awk -F': ' '{{print $2}}'")
        if not val: val = "N/A"
        print(f"  {GOLD}{v:<30}:{WHITE} {val}{RESET}")

def adb_shell():
    print(f"\n  {CYAN}🖥️  Launching ADB Shell... (type 'exit' to return){RESET}\n")
    os.system("adb shell")

def adb_sideload():
    zippath = input(f"\n  {GOLD}📂 Enter ZIP path (Enter = ~/Downloads): {WHITE}")
    print(f"{RESET}", end="")
    
    if not zippath:
        print(f"  {YELLOW}Listing ZIPs in downloads:{RESET}")
        if os.system(f"ls {DOWNLOADS}/*.zip 2>/dev/null") != 0:
            print(f"  {RED}No ZIP files found.{RESET}")
        zipname = input(f"  {GOLD}Enter ZIP filename: {WHITE}")
        zippath = f"{DOWNLOADS}/{zipname}"
        
    if check_file(zippath):
        print(f"\n  {CYAN}📦 Sideloading: {os.path.basename(zippath)}...{RESET}")
        os.system(f"adb sideload {zippath}")

def adb_screenshot():
    outfile = f"{PICTURES}/screenshot_{time.strftime('%Y%m%d_%H%M%S')}.png"
    print(f"\n  {CYAN}📸 Taking screenshot...{RESET}")
    os.system("adb shell screencap -p /sdcard/screen_tmp.png")
    os.system(f"adb pull /sdcard/screen_tmp.png {outfile}")
    os.system("adb shell rm /sdcard/screen_tmp.png")
    print(f"  {GREEN}✅ Saved: {WHITE}{outfile}{RESET}")

def adb_logcat():
    logfile = f"{DOWNLOADS}/logcat_{time.strftime('%Y%m%d_%H%M%S')}.txt"
    print(f"\n  {CYAN}📋 Starting logcat — Ctrl+C to stop{RESET}")
    print(f"  {GOLD}Saving to: {WHITE}{logfile}{RESET}\n")
    os.system(f"adb logcat | tee {logfile}")

def reboot_fastboot():
    print(f"\n  {YELLOW}⏳ Rebooting into Fastboot (ADB)... {{1/6}}{RESET}")
    os.system("adb reboot fastboot")

def reboot_recovery_adb():
    print(f"\n  {BLUE}🔄 Rebooting into Recovery (ADB)...{RESET}")
    os.system("adb reboot recovery")

def reboot_bootloader_adb():
    print(f"\n  {YELLOW}🚀 Rebooting into Bootloader (ADB)... {{6/6}}{RESET}")
    os.system("adb reboot bootloader")

def reboot_download_adb():
    print(f"\n  {CYAN}⬇️  Rebooting into Download mode (ADB)...{RESET}")
    os.system("adb reboot download")

# ================================================================
#   Fastboot Functions
# ================================================================

def reboot_recovery():
    print(f"\n  {BLUE}🔄 Rebooting into Recovery (Fastboot)... {{5/6}}{RESET}")
    os.system("fastboot reboot recovery")

def reboot_bootloader_fastboot():
    print(f"\n  {YELLOW}🚀 Rebooting into Bootloader (Fastboot)...{RESET}")
    os.system("fastboot reboot bootloader")

def reboot_download_fastboot():
    print(f"\n  {CYAN}⬇️  Rebooting into Download (Fastboot)...{RESET}")
    os.system("fastboot reboot download")

def reboot_system_fastboot():
    print(f"\n  {GREEN}🔁 Rebooting to System (Fastboot)...{RESET}")
    os.system("fastboot reboot")

def erase_system():
    if confirm("This will ERASE the system partition!"):
        print(f"\n  {RED}🗑  Erasing system partition... {{2/6}}{RESET}")
        os.system("fastboot erase system")

def erase_product():
    if confirm("This will ERASE the product partition!"):
        print(f"\n  {RED}🗑  Erasing product partition...{RESET}")
        os.system("fastboot erase product")

def format_data():
    if confirm("This will FORMAT all user DATA — factory reset!"):
        print(f"\n  {RED}⚠️  Formatting data (fastboot -w)...{RESET}")
        os.system("fastboot -w")

def oem_unlock():
    if confirm("This will UNLOCK the bootloader! All data will be WIPED!"):
        print(f"\n  {RED}🔓 Unlocking bootloader (OEM)...{RESET}")
        os.system("fastboot oem unlock")

def oem_lock():
    if confirm("This will LOCK the bootloader!"):
        print(f"\n  {YELLOW}🔒 Locking bootloader (OEM)...{RESET}")
        os.system("fastboot oem lock")

def flashing_unlock():
    if confirm("Enable flashing unlock?"):
        print(f"\n  {YELLOW}🔓 Flashing unlock...{RESET}")
        os.system("fastboot flashing unlock")

def flashing_lock():
    if confirm("This will LOCK flashing!"):
        print(f"\n  {YELLOW}🔒 Flashing lock...{RESET}")
        os.system("fastboot flashing lock")

# ================================================================
#   Flash Functions (original + new)
# ================================================================

def flash_product(): _flash("product")
def flash_system(): _flash("system")
def flash_recovery(): _flash("recovery")
def flash_boot(): _flash("boot")
def flash_init_boot(): _flash("init_boot")
def flash_vendor_boot(): _flash("vendor_boot")
def flash_vbmeta(): _flash("vbmeta")
def flash_vbmeta_system(): _flash("vbmeta_system")
def flash_vbmeta_vendor(): _flash("vbmeta_vendor")
def flash_vendor(): _flash("vendor")
def flash_dtbo(): _flash("dtbo")
def flash_super(): _flash("super")

def flash_vbmeta_disabled(): _flash_disabled("vbmeta")
def flash_vbmeta_system_disabled(): _flash_disabled("vbmeta_system")
def flash_vbmeta_vendor_disabled(): _flash_disabled("vbmeta_vendor")

def flash_custom():
    part_name = input(f"\n  {GOLD}📂 Partition name (e.g. boot, system, vendor): {WHITE}")
    custom_path = input(f"  {GOLD}📂 Full path to .img file: {WHITE}")
    print(f"{RESET}", end="")
    if part_name and check_file(custom_path):
        print(f"\n  {CYAN}⚡ Flashing {GOLD}{part_name}{CYAN} from {WHITE}{custom_path}{CYAN}...{RESET}")
        if os.system(f"fastboot flash {part_name} {custom_path}") == 0:
            print(f"  {GREEN}✅ Done!{RESET}")
        else:
            print(f"  {RED}❌ Failed!{RESET}")

# ================================================================
#   MiTools & Install Requirements
# ================================================================

def mitools():
    print(f"\n  {PURPLE}🛠  Launching MiTools (Xiaomi)...{RESET}")
    if shutil.which("mitool"):
        os.system("mitool")
    elif os.path.isfile("./mitool"):
        os.system("chmod +x ./mitool")
        os.system("./mitool")
    else:
        print(f"  {RED}❌ 'mitool' not found! Run [install] first.{RESET}")

# تم تصحيح الاسم هنا ليتوافق مع الاستدعاء
def install_requirements():
    print(f"\n  {CYAN}📦 Installing Requirements...{RESET}\n")
    os.system("sudo apt update -y && sudo apt upgrade -y")
    os.system("sudo apt install adb fastboot curl -y")
    os.system("curl -sS https://raw.githubusercontent.com/offici5l/MiTool/master/install.sh | bash")
    print(f"\n  {GREEN}✅ All installations completed!{RESET}")

# ================================================================
#   Run Sequence (Flash Pro + System)
# ================================================================

def run_sequence():
    clear_screen()
    print(f"\n  {GREEN}🚀 Full Flash Sequence{RESET}\n")
    print(f"  {WHITE}Steps:{RESET}")
    print(f"  {PURPLE}1{WHITE} Reboot to Fastboot (ADB)")
    print(f"  {PURPLE}2{WHITE} Erase System")
    print(f"  {PURPLE}3{WHITE} Flash Product")
    print(f"  {PURPLE}4{WHITE} Flash System")
    print(f"  {PURPLE}5{WHITE} Reboot Recovery\n")

    if not confirm("Start full flash sequence (Product + System)?"):
        return

    print(f"\n  {GOLD}[1/5]{RESET}"); reboot_fastboot(); time.sleep(5)
    print(f"\n  {GOLD}[2/5]{RESET}"); erase_system(); time.sleep(1)
    print(f"\n  {GOLD}[3/5]{RESET}"); flash_product(); time.sleep(1)
    print(f"\n  {GOLD}[4/5]{RESET}"); flash_system(); time.sleep(1)
    print(f"\n  {GOLD}[5/5]{RESET}"); reboot_recovery(); time.sleep(2)

    print(f"\n  {GREEN}✅ Full flash sequence completed!{RESET}")

# ================================================================
#   Sub Menu: ADB
# ================================================================

def show_adb_menu():
    while True:
        clear_screen()
        print(f"\n  {GOLD}╔══════════════════════ ADB MENU ══════════════════════╗{RESET}")
        print(f"  {GOLD}║{RESET}                                                      {GOLD}║{RESET}")
        print(f"  {PURPLE}[01]{WHITE} Check ADB Devices     {PURPLE}[02]{WHITE} Reboot Fastboot       ")
        print(f"  {PURPLE}[03]{WHITE} Reboot Recovery       {PURPLE}[04]{WHITE} Reboot Bootloader     ")
        print(f"  {PURPLE}[05]{WHITE} Reboot Download       {PURPLE}[06]{WHITE} Device Info           ")
        print(f"  {PURPLE}[07]{WHITE} ADB Shell             {PURPLE}[08]{WHITE} ADB Sideload          ")
        print(f"  {PURPLE}[09]{WHITE} Screenshot            {PURPLE}[10]{WHITE} Logcat                ")
        print(f"  {GOLD}║{RESET}                                                      {GOLD}║{RESET}")
        print(f"  {GOLD}╚══════════════════════════════════════════════════════╝{RESET}")
        print(f"  {RED}[b]{WHITE} ↩️  Back to Main Menu")
        print_footer()
        choice = input(f"\n  {GOLD}➤ Selection: {WHITE}")
        print(f"{RESET}", end="")
        
        if choice in ['1', '01']: checking_adb()
        elif choice in ['2', '02']: reboot_fastboot()
        elif choice in ['3', '03']: reboot_recovery_adb()
        elif choice in ['4', '04']: reboot_bootloader_adb()
        elif choice in ['5', '05']: reboot_download_adb()
        elif choice in ['6', '06']: device_info()
        elif choice in ['7', '07']: adb_shell()
        elif choice in ['8', '08']: adb_sideload()
        elif choice in ['9', '09']: adb_screenshot()
        elif choice == '10': adb_logcat()
        elif choice.lower() == 'b': return
        else:
            print(f"  {RED}❌ Invalid selection{RESET}")
            time.sleep(1)
            continue
        pause()

# ================================================================
#   Sub Menu: Fastboot
# ================================================================

def show_fastboot_menu():
    while True:
        clear_screen()
        print(f"\n  {GOLD}╔═══════════════════ FASTBOOT MENU ════════════════════╗{RESET}")
        print(f"\n  {CYAN}  ── Reboot Controls ──{RESET}")
        print(f"  {PURPLE}[01]{WHITE} Reboot Recovery       {PURPLE}[02]{WHITE} Reboot Bootloader    ")
        print(f"  {PURPLE}[03]{WHITE} Reboot Download       {PURPLE}[04]{WHITE} Reboot System        ")
        print(f"  {PURPLE}[05]{WHITE} Check Fastboot Devs   {PURPLE}[06]{WHITE} Device Fastboot Info ")
        print(f"\n  {CYAN}  ── Wipe / Erase ──{RESET}")
        print(f"  {RED}[07]{WHITE} Erase System          {RED}[08]{WHITE} Erase Product        ")
        print(f"  {RED}[09]{WHITE} Format Data (-w)")
        print(f"\n  {CYAN}  ── Unlock / Lock ──{RESET}")
        print(f"  {YELLOW}[10]{WHITE} OEM Unlock            {YELLOW}[11]{WHITE} OEM Lock             ")
        print(f"  {YELLOW}[12]{WHITE} Flashing Unlock       {YELLOW}[13]{WHITE} Flashing Lock        ")
        print(f"\n  {GOLD}  ╚═══════════════════════════════════════════════════╝{RESET}")
        print(f"  {RED}[b]{WHITE} ↩️  Back to Main Menu")
        print_footer()
        choice = input(f"\n  {GOLD}➤ Selection: {WHITE}")
        print(f"{RESET}", end="")

        if choice in ['1', '01']: reboot_recovery()
        elif choice in ['2', '02']: reboot_bootloader_fastboot()
        elif choice in ['3', '03']: reboot_download_fastboot()
        elif choice in ['4', '04']: reboot_system_fastboot()
        elif choice in ['5', '05']: checking_fastboot()
        elif choice in ['6', '06']: fastboot_info()
        elif choice in ['7', '07']: erase_system()
        elif choice in ['8', '08']: erase_product()
        elif choice in ['9', '09']: format_data()
        elif choice == '10': oem_unlock()
        elif choice == '11': oem_lock()
        elif choice == '12': flashing_unlock()
        elif choice == '13': flashing_lock()
        elif choice.lower() == 'b': return
        else:
            print(f"  {RED}❌ Invalid selection{RESET}")
            time.sleep(1)
            continue
        pause()

# ================================================================
#   Sub Menu: Flash Partitions
# ================================================================

def show_flash_menu():
    while True:
        clear_screen()
        print(f"\n  {GOLD}╔══════════════════════ FLASH MENU ════════════════════╗{RESET}")
        print(f"\n  {CYAN}  ── Standard Partitions ──{RESET}")
        print(f"  {PURPLE}[01]{WHITE} Flash Product         {PURPLE}[02]{WHITE} Flash System         ")
        print(f"  {PURPLE}[03]{WHITE} Flash Recovery        {PURPLE}[04]{WHITE} Flash Boot           ")
        print(f"  {PURPLE}[05]{WHITE} Flash init_boot       {PURPLE}[06]{WHITE} Flash vendor_boot    ")
        print(f"  {PURPLE}[07]{WHITE} Flash Vendor          {PURPLE}[08]{WHITE} Flash DTBO           ")
        print(f"  {PURPLE}[09]{WHITE} Flash Super")
        print(f"\n  {CYAN}  ── vbmeta ──{RESET}")
        print(f"  {PURPLE}[10]{WHITE} Flash vbmeta          {PURPLE}[11]{WHITE} Flash vbmeta_system  ")
        print(f"  {PURPLE}[12]{WHITE} Flash vbmeta_vendor")
        print(f"\n  {CYAN}  ── vbmeta DISABLED (verity off) ──{RESET}")
        print(f"  {YELLOW}[13]{WHITE} vbmeta disabled")
        print(f"  {YELLOW}[14]{WHITE} vbmeta_system disabled")
        print(f"  {YELLOW}[15]{WHITE} vbmeta_vendor disabled")
        print(f"\n  {CYAN}  ── Custom ──{RESET}")
        print(f"  {GREEN}[16]{WHITE} Flash Custom Partition (choose name + path)")
        print(f"\n  {GOLD}  ╚═══════════════════════════════════════════════════╝{RESET}")
        print(f"  {RED}[b]{WHITE} ↩️  Back to Main Menu")
        print_footer()
        choice = input(f"\n  {GOLD}➤ Selection: {WHITE}")
        print(f"{RESET}", end="")

        if choice in ['1', '01']: flash_product()
        elif choice in ['2', '02']: flash_system()
        elif choice in ['3', '03']: flash_recovery()
        elif choice in ['4', '04']: flash_boot()
        elif choice in ['5', '05']: flash_init_boot()
        elif choice in ['6', '06']: flash_vendor_boot()
        elif choice in ['7', '07']: flash_vendor()
        elif choice in ['8', '08']: flash_dtbo()
        elif choice in ['9', '09']: flash_super()
        elif choice == '10': flash_vbmeta()
        elif choice == '11': flash_vbmeta_system()
        elif choice == '12': flash_vbmeta_vendor()
        elif choice == '13': flash_vbmeta_disabled()
        elif choice == '14': flash_vbmeta_system_disabled()
        elif choice == '15': flash_vbmeta_vendor_disabled()
        elif choice == '16': flash_custom()
        elif choice.lower() == 'b': return
        else:
            print(f"  {RED}❌ Invalid selection{RESET}")
            time.sleep(1)
            continue
        pause()

# ================================================================
#   Main Menu
# ================================================================

def main_menu():
    while True:
        clear_screen()
        print(f"\n  {GOLD}╔══════════════════════ MAIN MENU ═════════════════════╗{RESET}")
        print(f"  {GOLD}║{RESET}                                                      {GOLD}║{RESET}")
        print(f"  {PURPLE}  [1]{WHITE}  📱  ADB Commands                                 ")
        print(f"  {CYAN}  [2]{WHITE}  ⚡  Fastboot Commands                             ")
        print(f"  {GREEN}  [3]{WHITE}  🔥  Flash Partitions                             ")
        print(f"  {YELLOW}  [4]{WHITE}  🚀  Run Full Flash Sequence (Prod + Sys)         ")
        print(f"  {PURPLE}  [5]{WHITE}  🛠   MiTools (Xiaomi)                            ")
        print(f"  {CYAN}  [6]{WHITE}  📦  Install Requirements                         ")
        print(f"  {GOLD}║{RESET}                                                      {GOLD}║{RESET}")
        print(f"  {RED}  [q]{WHITE}  ❌  Exit                                         ")
        print(f"  {GOLD}╚══════════════════════════════════════════════════════╝{RESET}")
        print_footer()
        choice = input(f"\n  {GOLD}➤ Selection: {WHITE}")
        print(f"{RESET}", end="")

        if choice == '1':
            show_adb_menu()
        elif choice == '2':
            show_fastboot_menu()
        elif choice == '3':
            show_flash_menu()
        elif choice == '4':
            run_sequence()
            pause()
        elif choice == '5':
            mitools()
            pause()
        elif choice == '6':
            install_requirements()
            pause()
        elif choice.lower() in ['q', 'exit']:
            print(f"\n  {YELLOW}👋 Goodbye, AKRO! See you next time! 🐼⚡{RESET}\n")
            sys.exit(0)
        else:
            print(f"  {RED}❌ Invalid selection, please try again.{RESET}")
            time.sleep(1)

# ================================================================
#   Entry Point
# ================================================================

if __name__ == "__main__":
    try:
        auto_check_tools()
        main_menu()
    except KeyboardInterrupt:
        print(f"\n  {YELLOW}👋 Program interrupted. Goodbye, AKRO! 🐼⚡{RESET}\n")
        sys.exit(0)
