# MantOS WiFi Vault

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Windows](https://img.shields.io/badge/Windows-netsh_CLI-0078D6?style=for-the-badge&logo=windows11&logoColor=white)](https://learn.microsoft.com/en-us/windows/)
[![Zero_Deps](https://img.shields.io/badge/Zero_Deps-Stdlib_Only-059669?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/library/)

A lightweight pure-Python Windows CLI utility that queries native `netsh wlan` profiles to list saved Wi-Fi networks and reveal stored passphrases locally without third-party packages.

![MantOS WiFi Vault Preview](screenshots/preview.png)


---

## Why This Project?

Checking forgotten Wi-Fi passwords across multiple saved Windows profiles normally requires clicking through nested Network Adapter dialogs one profile at a time.

* Automates `netsh wlan show profiles` and `netsh wlan show profile <name> key=clear` lookups into a clean formatted console table.
* Runs 100% offline using Python standard library (`subprocess`, `typing`) with zero external dependencies.

---

## Features

| Feature | Description | Status |
|---|---|---|
| Automatic Profile Discovery | Enumerates all wireless LAN profiles stored on the current Windows system. | Complete |
| Clear-Key Password Lookup | Extracts stored `Key Content` passphrases cleanly using `netsh` with backslash-safe UTF-8 decoding. | Complete |
| Zero External Dependencies | Built entirely with Python standard library (`subprocess`, `typing`). | Complete |

---

## Tech Stack & Dependencies

| Layer | Technology | Purpose |
|---|---|---|
| Core Runtime | Python 3 (`subprocess`, `typing`) | Executes Windows `netsh wlan` commands and formats profile/password output |
| System Interface | Windows `netsh wlan` CLI | Reads local saved wireless profiles and passphrases offline |

---

## Project Structure

```text
MantOS WiFi Vault/
├── MantOS_WiFi_Vault.py                   # Application source & entry point
├── LICENSE                                # MIT License
├── README.md                             
├── .gitignore                            
├── assets/
│   └── icons/
│       └── my_icon.ico
├── docs/
│   ├── HOW_TO_USE.txt
│   └── LICENSE.txt
├── MantOS - WiFi Vault Setup.exe      # Signed Windows installer
└── screenshots/
    └── preview.png
```

---

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/mantrariziya/WiFiVault.git
   cd WiFiVault
   ```
2. Run the application:
   ```bash
   python MantOS_WiFi_Vault.py
   ```
3. Note: Designed for Windows (`netsh wlan`). Some restricted enterprise profiles may require Administrator privileges.
4. Optional (Windows): Install via `MantOS - WiFi Vault Setup.exe` (also available in **Releases**).

---

## Author

Mantra Riziya

[![Portfolio](https://img.shields.io/badge/Portfolio-mantos.in-22D3EE?style=flat&logo=googlechrome&logoColor=white)](https://mantos.in)
[![GitHub](https://img.shields.io/badge/GitHub-mantrariziya-181717?style=flat&logo=github)](https://github.com/mantrariziya)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-mantra--riziya-0A66C2?style=flat&logo=linkedin)](https://linkedin.com/in/mantra-riziya-7aa1752b6)
[![Email](https://img.shields.io/badge/Email-riziyamantra@gmail.com-D14836?style=flat&logo=gmail)](mailto:riziyamantra@gmail.com)

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
