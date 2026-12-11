# ------------------------------------------------------------------------------
# MantOS WiFi Vault - Saved WiFi Credentials Viewer
# ------------------------------------------------------------------------------
import subprocess
from typing import List, Tuple

def get_wifi_profiles() -> List[str]:
    """Retrieve all WiFi profiles stored on the system"""
    try:
        data = subprocess.check_output(
            ['netsh', 'wlan', 'show', 'profiles'],
            encoding='utf-8',
            errors="backslashreplace"
        ).split('\n')
        
        return [i.split(":")[1].strip() for i in data if "All User Profile" in i]
    except subprocess.CalledProcessError:
        print("Error: Unable to retrieve WiFi profiles")
        return []

def get_wifi_password(profile_name: str) -> Tuple[str, str]:
    """Retrieve password for a specific WiFi profile"""
    try:
        results = subprocess.check_output(
            ['netsh', 'wlan', 'show', 'profile', profile_name, 'key=clear'],
            encoding='utf-8',
            errors="backslashreplace"
        ).split('\n')
        
        password = [b.split(":")[1].strip() for b in results if "Key Content" in b]
        return profile_name, password[0] if password else "No password found"
    except subprocess.CalledProcessError:
        return profile_name, "ENCODING ERROR"
    except Exception as e:
        return profile_name, f"ERROR: {str(e)}"

def main():
    # Get all WiFi profiles
    profiles = get_wifi_profiles()
    
    if not profiles:
        print("No WiFi profiles found.")
        return

    # Print header
    print("\nWiFi Profiles and Passwords")
    print("-" * 50)
    print("{:<30} | {:<}".format("WiFi Name", "Password"))
    print("-" * 50)

    for profile in profiles:
        name, password = get_wifi_password(profile)
        print("{:<30} | {:<}".format(name, password))

if __name__ == "__main__":
    try:
        main()
        input("\nPress Enter to exit...")
    except KeyboardInterrupt:
        print("\nProgram terminated by user.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {str(e)}")