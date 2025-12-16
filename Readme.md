
# React2Shell - RCE Scanner & Exploit Tool for CVE-2025-55182 & CVE-2025-66478

![React2Shell Banner](https://img.shields.io/badge/React2Shell-Security%20Tool-red)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/Version-1.0-blue)

**React2Shell** is a comprehensive security assessment tool designed to detect and exploit CVE-2025-55182 and CVE-2025-66478 vulnerabilities in React Server Components (RSC) and Next.js applications. This tool provides both scanning capabilities for vulnerability detection and exploitation features for authorized penetration testing.

**DISCLAIMER**: This tool is for **educational purposes and authorized security testing only**. Unauthorized use against systems you don't own or have explicit permission to test is illegal and unethical.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Modules](#modules)
  - [Scanner Module](#scanner-module)
  - [Exploit Module](#exploit-module)
- [File Structure](#file-structure)
- [Configuration Examples](#configuration-examples)
- [Output Format](#output-format)
- [Legal & Ethical Considerations](#legal--ethical-considerations)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)


---

## Overview (Big Picture)

The text is explaining **two security bugs (vulnerabilities)** found in **React Server Components** and **Next.js**.
These bugs are **serious** because, if abused, they can let an attacker **run their own code on a server**.

The tool mentioned is meant for **security testing** (checking if a website is vulnerable).

---

##  What is a CVE?

**CVE** stands for **Common Vulnerabilities and Exposures**.

* A CVE is a **public ID number** given to a security bug
* Example: `CVE-2025-55182`
* It helps security researchers and developers **talk about the same bug**

- Think of a CVE like a **serial number for a security problem**

---

##  What are these vulnerabilities?

### **CVE-2025-55182**

### **CVE-2025-66478**

These are **critical vulnerabilities**, meaning:

* They are **very dangerous**
* They can cause **full system compromise** if not fixed

They affect:

* **React Server Components**
* **Next.js applications**

---

##  What are React Server Components?

**React Server Components** are a feature of React where:

* Some code runs **on the server**
* Instead of in the browser (client)

Why this matters:

* Server code has **more power**
* If server code is tricked, the **whole server** can be affected


---

##  What is Remote Code Execution (RCE)?

**Remote Code Execution (RCE)** means:

> An attacker can make the server run commands they choose

In simple words:

* The attacker sends a special request
* The server accidentally **runs attacker code**
* This can lead to:

  * Reading files
  * Changing data
  * Taking full control of the server

 This is one of the **most dangerous types of vulnerabilities**

---

##  What is “prototype pollution”?

This sounds scary, but here’s a simple explanation 

### Prototype (simple explanation)

In JavaScript:

* Objects can **inherit properties**
* There is a shared “base object” called a **prototype**

### Prototype pollution means:

* An attacker **adds or changes properties** in this shared base
* This affects **all objects** that rely on it

 Think of it like:

> Someone poisons the water tank → everyone using the water is affected

---

##  What is `multipart/form-data`?

This is a **data format** used when:

* Uploading files
* Submitting forms with images or files

Example uses:

* Profile picture upload
* File submission forms

The problem here:

* The server **parses (reads)** this data
* A bug in parsing allows **prototype pollution**

---

##  What does this tool provide?

Now let’s explain the features **one by one**.

---

###  Vulnerability Detection

**What it means:**

* The tool checks if a website is vulnerable
* It does this **without harming anything**

**Non‑intrusive** means:

* No damage
* No commands executed
* Just checking behavior

 Like gently testing if a door is unlocked without opening it

---

###  RCE Exploitation (Proof‑of‑Concept)

**Proof‑of‑Concept (PoC)** means:

* A **safe demonstration**
* Shows that the bug is real

**Interactive shell** means:

* A command interface
* Like typing commands into a terminal

 Important:

* This should **only be used on systems you own or have permission for**

---

###  WAF Bypass

**WAF** = **Web Application Firewall**

A WAF:

* Protects websites
* Blocks suspicious requests

**Bypass** means:

* Creating requests that **avoid detection**

**Advanced payload generation** means:

* Carefully crafted data
* Designed to slip past filters

 Think of it like disguising a message so a guard doesn’t notice it

---

###  Multi‑threaded Scanning

**Thread** = a worker doing a task

**Multi‑threaded** means:

* Many workers at the same time
* Faster scanning

Example:

* 1 thread → checks 1 site at a time
* 10 threads → checks 10 sites at once

- Like having multiple people checking doors instead of just one

---

## Simple Summary

In very simple words:

* These CVEs are **serious security bugs**
* They affect **React and Next.js servers**
* They can allow **running attacker code**
* The tool:

  * Checks safely if a site is vulnerable
  * Can demonstrate the issue
  * Can scan many sites quickly
  * Tries to avoid security filters

---


---


## Features

### Scanner Module

* **Safe Side-Channel Detection** *(indirect safe check)*: Non-intrusive vulnerability checking
* **RCE PoC Verification** *(code execution test)*: Active verification of exploitability
* **Multi-threaded Scanning** *(parallel scanning)*: Scan multiple targets concurrently (1–100 threads)
* **WAF Bypass** *(firewall evasion)*: Add junk data to evade content inspection (1KB–1MB)
* **Vercel WAF Bypass** *(Vercel firewall evasion)*: Specialized payload for Vercel deployments
* **Custom Path Testing** *(specific URL testing)*: Test specific endpoints beyond root path
* **Redirect Following** *(auto URL forwarding)*: Automatically follow same-host redirects
* **Custom Headers** *(extra HTTP data)*: Add authentication or custom HTTP headers
* **JSON Output** *(structured data format)*: Detailed results export for reporting
* **Progress Tracking** *(scan status display)*: Real-time progress with tqdm integration

---

### Exploit Module

* **Remote Command Execution** *(run server commands)*: Execute arbitrary commands on vulnerable servers
* **Interactive Shell** *(live command interface)*: Full interactive filesystem navigation
* **Cross-Platform Support** *(multi‑OS support)*: Windows (PowerShell) and Linux (Bash) payloads
* **File Operations** *(file handling)*: Read, list, search, and download files
* **System Enumeration** *(system info gathering)*: User, processes, environment variables
* **Filesystem Navigation** *(directory movement)*: cd, ls, cat, find, tree commands
* **Command History** *(previous commands)*: Shell-like command interface
* **Error Handling** *(failure management)*: Graceful error recovery and timeouts



---

##  Installation

### Prerequisites
- **Python 3.9** or higher
- **pip** package manager
- **Git** (optional, for cloning repository)

### Quick Install

```bash
# Clone the repository
git clone https://github.com/abdullahkhaver/react2shell
cd react2shell

# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate   # Linux/macOS

# Install dependencies
pip3 install -r requirements.txt
```

---

### Manual Installation

```bash
# Install core dependencies individually
pip3 install requests tqdm

```
---

### File Structure
```
react2shell/
├── main.py              # Main interactive interface
├── scanner.py           # Vulnerability scanner module
├── exploit.py          # RCE exploitation module
├── README.md           # This documentation
├── requirements.txt    # Python dependencies
├── hosts.txt          # Example target list
├── paths.txt          # Example paths to test
└── scan_results.json  # Example output file
```

---

##  Usage

### Starting the Tool

```bash
# Start the interactive interface
python3 main.py
```

You'll be presented with the main menu:
```
╔══════════════════════════════════════════════════════════╗
║                    MAIN MENU                             ║
╠══════════════════════════════════════════════════════════╣
║                                                          ║
║  1. Scanner - Vulnerability Detection                    ║
║     • Scan single target or list                         ║
║     • Safe detection or RCE PoC                          ║
║     • WAF bypass options                                 ║
║     • Multi-threaded scanning                            ║
║                                                          ║
║  2. Exploit - RCE & Interactive Shell                    ║
║     • Execute remote commands                            ║
║     • Interactive file system navigation                 ║
║     • Windows/Linux payload support                      ║
║     • Download files, search, enumerate                  ║
║                                                          ║
║  3. Help & Documentation                                 ║
║  4. Exit                                                 ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

### Module Selection

1. **Press 1** for Scanner Module
2. **Press 2** for Exploit Module  
3. **Press 3** for Help & Documentation
4. **Press 4** to Exit

---

## 🔧 Modules

### Scanner Module

The scanner provides comprehensive vulnerability detection with multiple operation modes:

#### Interactive Mode
```bash
# Follow the interactive prompts
Select option [1-4]: 1
```

You'll be guided through:
1. **Target Selection**: Single URL or file with multiple hosts
2. **Scan Options**: Threads, timeout, SSL verification
3. **Detection Options**: Safe check vs RCE PoC, WAF bypass
4. **Path Options**: Custom paths beyond root endpoint
5. **Output Options**: Save results, verbosity, colors

#### Command Line Mode
```bash
# Direct usage of scanner.py
python scanner.py -u https://target.com
python scanner.py -l hosts.txt -t 20 -o results.json
python scanner.py -u https://target.com --safe-check
python scanner.py -u https://target.com --waf-bypass --waf-bypass-size 256
```

#### Scanner Arguments
| Argument | Description | Default |
|----------|-------------|---------|
| `-u, --url` | Single target URL | Required |
| `-l, --list` | File with list of hosts | Required |
| `-t, --threads` | Concurrent threads | 10 |
| `--timeout` | Request timeout (seconds) | 10 |
| `--safe-check` | Non-intrusive detection | False |
| `--windows` | Use Windows payload | False |
| `--waf-bypass` | Enable WAF bypass | False |
| `--waf-bypass-size` | Junk data size (KB) | 128 |
| `--vercel-waf-bypass` | Vercel-specific bypass | False |
| `--path` | Custom path to test | Multiple |
| `--path-file` | File with paths to test | None |
| `-H, --header` | Custom HTTP header | Multiple |
| `-o, --output` | Output JSON file | None |
| `--all-results` | Save all results | False |
| `-v, --verbose` | Verbose output | False |
| `-q, --quiet` | Quiet mode | False |
| `-k, --insecure` | Disable SSL verify | False |

### Exploit Module

The exploit module provides RCE capabilities for confirmed vulnerable targets:

#### Interactive Mode
```bash
# Follow the interactive prompts
Select option [1-4]: 2
```

You'll be guided through:
1. **Target Configuration**: Vulnerable server URL
2. **Payload Options**: Windows vs Linux payload
3. **Operation Mode**: Single command or interactive shell

#### Command Line Mode
```bash
# Direct usage of exploit.py
python exploit.py -u http://vulnerable.com -c "whoami"
python exploit.py -u http://vulnerable.com -c "ls -la" --linux
python exploit.py -u http://vulnerable.com -i
python exploit.py -u http://vulnerable.com -c "type C:\\Users\\Public\\flag.txt"
```

#### Exploit Arguments
| Argument | Description | Default |
|----------|-------------|---------|
| `-u, --url` | Target URL | Required |
| `-c, --command` | Command to execute | Required* |
| `-i, --interactive` | Start interactive shell | False |
| `--linux` | Use Linux payload | False |
| `--timeout` | Command timeout | 30 |

\* Required unless `-i` is used

#### Interactive Shell Commands
```
NAVIGATION:                FILES:
  pwd                        cat <file>
  cd <path>                  type <file>
  cd ~                       head <file>
  cd ..                      info <path>

LISTING:                   SEARCH:
  ls [path]                  find <pattern>
  ll [path]                  grep <pattern> <file>
  dir [path]
  tree [path]

SYSTEM:                    OTHER:
  whoami                     ! <raw command>
  hostname                   help
  env                        exit/quit
  ps
```

---

##  File Structure

### Required Files
- **main.py**: Primary interactive interface
- **scanner.py**: Vulnerability detection module  
- **exploit.py**: Remote code execution module

### Optional Files
- **hosts.txt**: List of target hosts (one per line)
- **paths.txt**: List of paths to test (one per line)
- **scan_results.json**: Output from scans

### Example hosts.txt
```txt
https://target1.com
http://target2.com:3000
target3.com
192.168.1.100:8080
```

### Example paths.txt
```txt
/
/_next
/api
/api/auth
/app
/admin
```

---

##  Configuration Examples

### Basic Vulnerability Scan
```bash
python main.py
# Select: 1 (Scanner)
# Target: Single URL: https://example.com
# Options: Defaults (safe-check enabled)
```

### Aggressive RCE Verification
```bash
python scanner.py -u https://example.com --waf-bypass --windows
```

### Mass Scanning with Custom Paths
```bash
python scanner.py -l hosts.txt -t 50 --path-file paths.txt -o results.json
```

### Exploit with Single Command
```bash
python exploit.py -u http://vulnerable.com -c "cat /etc/passwd" --linux
```

### Interactive Shell Session
```bash
python exploit.py -u http://vulnerable.com -i
```

### With Authentication Headers
```bash
python scanner.py -u https://example.com -H "Authorization: Bearer token" -H "X-API-Key: value"
```

---

##  Output Format

### Scan Results (JSON)
```json
{
  "scan_time": "2025-01-15T10:30:00Z",
  "total_results": 5,
  "results": [
    {
      "host": "https://target.com",
      "vulnerable": true,
      "status_code": 500,
      "error": null,
      "final_url": "https://target.com/_next",
      "tested_url": "https://target.com/",
      "timestamp": "2025-01-15T10:30:05Z"
    }
  ]
}
```

### Console Output Examples
```
[VULNERABLE] https://target.com - Status: 500
  -> Redirected to: https://target.com/_next

[NOT VULNERABLE] https://safe.com - Status: 200

[ERROR] https://down.com - Connection refused
```

---

##  Legal & Ethical Considerations

###  PROHIBITED USES
- Testing systems without explicit written authorization
- Scanning public infrastructure without permission
- Using in production environments without approval
- Any illegal or unauthorized activities

###  ETHICAL USAGE GUIDELINES
1. **Always obtain written permission** before testing
2. **Use safe-check mode** first in production environments
3. **Respect rate limits** and scanning policies
4. **Report vulnerabilities** responsibly to vendors
5. **Use in isolated lab environments** for testing
6. **Follow responsible disclosure** practices

### LEGAL DISCLAIMER
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND. THE AUTHOR IS NOT RESPONSIBLE FOR ANY MISUSE OR DAMAGE CAUSED BY THIS PROGRAM. USERS ASSUME ALL RESPONSIBILITY AND RISK.

---

## 🔧 Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'requests'`
**Solution**: Install dependencies: `pip install requests tqdm`

**Issue**: Connection refused/timeout errors
**Solution**: 
- Verify target is accessible
- Check firewall rules
- Try HTTP instead of HTTPS
- Increase timeout: `--timeout 30`

**Issue**: SSL certificate errors
**Solution**: Use `-k` flag to disable SSL verification

**Issue**: WAF blocking requests
**Solution**: 
- Enable WAF bypass: `--waf-bypass`
- Increase junk data size: `--waf-bypass-size 512`
- Use Vercel bypass: `--vercel-waf-bypass`

**Issue**: False negatives
**Solution**:
- Try different paths: `--path /_next --path /api`
- Disable safe-check for RCE PoC
- Check for redirects

### Performance Tips
- Use appropriate thread count (10-50 usually optimal)
- Adjust timeout based on network conditions
- Use quiet mode (`-q`) for batch processing
- Save results to file for later analysis

---

##  Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a Pull Request

### Development Setup
```bash
# Clone and setup development environment
git clone https://github.com/abdullahkhaver/react2shell.git
cd react2shell
python -m venv venv
source venv/bin/activate  
pip install -r requirements.txt
```

### Code Style
- Follow PEP 8 guidelines
- Add type hints for functions
- Include docstrings for modules and functions
- Test changes thoroughly before submitting

---

##  License

This project is licensed under the MIT License - see the LICENSE file for details.

```
MIT License

Copyright (c) 2025 Abdullah Khaver

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## Acknowledgments

- **Assetnote Security Research Team** for initial vulnerability discovery
- **React & Next.js Security Teams** for patches and advisories
- **Open-source security community** for collaboration and testing

---

##  Support

For issues, questions, or support:
- **GitHub Issues**: [github.com/abdullahkhaver/react2shell/issues](https://github.com/abdullahkhaver/react2shell/issues)
- **Security Reports**: Please report security issues responsibly

**Remember**: Always use this tool ethically, legally, and with proper authorization.

---
*Last Updated: Decembr 2025 | Version: 1.0 | Author: Abdullah Khaver*
```

This comprehensive README includes:

1. **Project Overview**: Clear description of what the tool does
2. **Installation Instructions**: Step-by-step setup guide
3. **Usage Documentation**: Both interactive and command-line usage
4. **Module Details**: Complete documentation of scanner and exploit modules
5. **Configuration Examples**: Real-world usage examples
6. **Legal Section**: Clear ethical guidelines and disclaimer
7. **Troubleshooting**: Common issues and solutions
8. **Contributing Guidelines**: For community contributions
9. **License Information**: MIT license details
10. **Professional Formatting**: Badges, tables, and clear organization

```
---

# Note : This Tool is built on linux for linux users if you use a piece of shit (Windows) then get rid of it and install linux and then install this tool dont disrespect the glory of linux