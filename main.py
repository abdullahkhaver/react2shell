#!/usr/bin/env python3

import sys
import os
import json
from pathlib import Path
from typing import List, Optional, Tuple, Dict, Any

try:
    import pyfiglet
    PYFIGLET_AVAILABLE = True
except ImportError:
    PYFIGLET_AVAILABLE = False

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from scanner import (
        Colors,
        colorize,
        print_banner,
        parse_headers,
        normalize_host,
        check_vulnerability,
        load_hosts,
        load_paths,
        save_results,
        print_result
    )
    SCANNER_AVAILABLE = True
except ImportError:
    print("Warning: Scanner module not found. Scanning features disabled.")
    SCANNER_AVAILABLE = False

try:
    from exploit import (
        exploit,
        interactive_shell,
        FileSystemNavigator
    )
    EXPLOIT_AVAILABLE = True
except ImportError:
    print("Warning: Exploit module not found. Exploitation features disabled.")
    EXPLOIT_AVAILABLE = False


class MainMenu:
    
    def __init__(self):
        self.clear_screen()
        self.print_welcome_banner()
        
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_welcome_banner(self):
        if PYFIGLET_AVAILABLE:
            try:
                fig = pyfiglet.Figlet(font='slant', width=80)
                banner_text = fig.renderText('React2Shell')
                
                print(f"{Colors.RED}{Colors.BOLD}")
                print("=" * 80)
                print(banner_text)
                print("=" * 80)
                print(f"{Colors.RESET}")
                
            except:
                fig = pyfiglet.Figlet(font='standard', width=80)
                banner_text = fig.renderText('React2Shell')
                print(f"{Colors.RED}{Colors.BOLD}")
                print("=" * 80)
                print(banner_text)
                print("=" * 80)
                print(f"{Colors.RESET}")
        
        author_info = f"""
{Colors.CYAN}{Colors.BOLD}
╔═════════════════════════════════════════════======═════=════════╗
║                    CREATED BY ABDULLAH KHAVER                   ║
║                    github.com/abdullahkhaver                    ║
╚═════════════════════════════════════════════════════════=======═╝
{Colors.RESET}
"""
        print(author_info)
        
        tool_info = f"""
{Colors.YELLOW}
   CVE-2025-55182 & CVE-2025-66478 Scanner & Exploit
        For authorized testing only!
{Colors.RESET}
"""
        print(tool_info)
    
    def print_menu(self):
        menu = f"""
{Colors.CYAN}{Colors.BOLD}
╔══════════════════════════════════════════════════════════╗
║                    MAIN MENU                             ║
╠══════════════════════════════════════════════════════════╣
║                                                          ║
"""
        
        if SCANNER_AVAILABLE:
            menu += f"""║  {Colors.GREEN}1. {Colors.CYAN}Scanner - Vulnerability Detection          {Colors.CYAN}║
║     • Scan single target or list                    {Colors.CYAN}║
║     • Safe detection or RCE PoC                     {Colors.CYAN}║
║     • WAF bypass options                            {Colors.CYAN}║
║     • Multi-threaded scanning                       {Colors.CYAN}║
"""
        else:
            menu += f"""║  {Colors.RED}1. Scanner (UNAVAILABLE)                     {Colors.CYAN}║
"""
        
        menu += f"""║                                                          {Colors.CYAN}║
"""
        
        if EXPLOIT_AVAILABLE:
            menu += f"""║  {Colors.GREEN}2. {Colors.CYAN}Exploit - RCE & Interactive Shell           {Colors.CYAN}║
║     • Execute remote commands                       {Colors.CYAN}║
║     • Interactive file system navigation            {Colors.CYAN}║
║     • Windows/Linux payload support                 {Colors.CYAN}║
║     • Download files, search, enumerate             {Colors.CYAN}║
"""
        else:
            menu += f"""║  {Colors.RED}2. Exploit (UNAVAILABLE)                    {Colors.CYAN}║
"""
        
        menu += f"""║                                                          {Colors.CYAN}║
║  {Colors.YELLOW}3. {Colors.CYAN}Help & Documentation                      {Colors.CYAN}║
║  {Colors.YELLOW}4. {Colors.CYAN}Exit                                      {Colors.CYAN}║
║                                                          {Colors.CYAN}║
╚══════════════════════════════════════════════════════════╝
{Colors.RESET}
"""
        print(menu)
    
    def get_menu_choice(self) -> int:
        while True:
            try:
                choice = input(f"{Colors.CYAN}Select option [1-4]: {Colors.RESET}").strip()
                if choice in ['1', '2', '3', '4']:
                    return int(choice)
                print(f"{Colors.YELLOW}Please enter a number between 1 and 4{Colors.RESET}")
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Exiting...{Colors.RESET}")
                sys.exit(0)
            except:
                print(f"{Colors.YELLOW}Invalid input{Colors.RESET}")
    
    def show_help(self):
        self.clear_screen()
        
        help_text = f"""
{Colors.BLUE}{Colors.BOLD}
╔══════════════════════════════════════════════════════════════╗
║                    HELP & DOCUMENTATION                      ║
╚══════════════════════════════════════════════════════════════╝
{Colors.RESET}

{Colors.CYAN}{Colors.BOLD}CVE INFORMATION:{Colors.RESET}
{Colors.WHITE}• CVE-2025-55182: React Server Components (RSC) Prototype Pollution
• CVE-2025-66478: Next.js RCE via multipart/form-data parsing{Colors.RESET}

{Colors.CYAN}{Colors.BOLD}SCANNER FEATURES:{Colors.RESET}
{Colors.WHITE}• Multi-threaded vulnerability scanning
• Safe side-channel detection (non-intrusive)
• RCE Proof-of-Concept testing
• WAF bypass with junk data injection
• Vercel WAF bypass variant
• Custom path testing
• JSON output with detailed results
• Redirect following{Colors.RESET}

{Colors.CYAN}{Colors.BOLD}EXPLOIT FEATURES:{Colors.RESET}
{Colors.WHITE}• Remote command execution
• Interactive shell with filesystem navigation
• File upload/download capabilities
• Directory listing and searching
• Process enumeration
• Environment variable dumping
• Windows and Linux payloads{Colors.RESET}

{Colors.CYAN}{Colors.BOLD}USAGE TIPS:{Colors.RESET}
{Colors.WHITE}1. Always test in authorized environments only
2. Use safe-check first to avoid disrupting services
3. For production systems, use non-intrusive options
4. Save results for documentation and reporting
5. The interactive shell supports most common commands{Colors.RESET}

{Colors.CYAN}{Colors.BOLD}LEGAL DISCLAIMER:{Colors.RESET}
{Colors.RED}This tool is for educational purposes and authorized testing only.
Unauthorized use against systems you do not own or have permission to
test is illegal and unethical. Use responsibly.{Colors.RESET}

{Colors.CYAN}Press Enter to return to main menu...{Colors.RESET}
"""
        print(help_text)
        input()
        self.clear_screen()
    
    def run(self):
        while True:
            self.print_menu()
            choice = self.get_menu_choice()
            
            if choice == 1:
                if SCANNER_AVAILABLE:
                    self.run_scanner()
                else:
                    print(f"{Colors.RED}Scanner module not available.{Colors.RESET}")
                    print(f"{Colors.YELLOW}Make sure scanner.py is in the same directory.{Colors.RESET}")
                    input(f"{Colors.CYAN}Press Enter to continue...{Colors.RESET}")
            elif choice == 2:
                if EXPLOIT_AVAILABLE:
                    self.run_exploit()
                else:
                    print(f"{Colors.RED}Exploit module not available.{Colors.RESET}")
                    print(f"{Colors.YELLOW}Make sure exploit.py is in the same directory.{Colors.RESET}")
                    input(f"{Colors.CYAN}Press Enter to continue...{Colors.RESET}")
            elif choice == 3:
                self.show_help()
            elif choice == 4:
                print(f"{Colors.GREEN}Goodbye!{Colors.RESET}")
                sys.exit(0)


class InteractiveScanner:
    
    def __init__(self):
        self.config = {}
        
    def print_header(self):
        if PYFIGLET_AVAILABLE:
            try:
                fig = pyfiglet.Figlet(font='small', width=60)
                scanner_text = fig.renderText('SCANNER')
                
                print(f"\n{Colors.CYAN}{Colors.BOLD}")
                print("=" * 60)
                print(scanner_text)
                print("=" * 60)
                print(f"{Colors.RESET}")
            except:
                print(f"\n{Colors.CYAN}{Colors.BOLD}")
                print("=" * 60)
                print("REACT2SHELL SCANNER")
                print("=" * 60)
                print(f"{Colors.RESET}")
        else:
            print(f"\n{Colors.CYAN}{Colors.BOLD}")
            print("=" * 60)
            print("REACT2SHELL SCANNER")
            print("=" * 60)
            print(f"{Colors.RESET}")
    
    def ask_yes_no(self, question: str, default: bool = False) -> bool:
        default_str = "Y/n" if default else "y/N"
        while True:
            response = input(f"{Colors.CYAN}{question} [{default_str}]: {Colors.RESET}").strip().lower()
            if not response:
                return default
            if response in ['y', 'yes']:
                return True
            if response in ['n', 'no']:
                return False
            print(f"{Colors.YELLOW}Please enter 'y' or 'n'{Colors.RESET}")
    
    def ask_number(self, question: str, default: int, min_val: int = 1, max_val: int = 100) -> int:
        while True:
            response = input(f"{Colors.CYAN}{question} [{default}]: {Colors.RESET}").strip()
            if not response:
                return default
            try:
                num = int(response)
                if min_val <= num <= max_val:
                    return num
                print(f"{Colors.YELLOW}Please enter a number between {min_val} and {max_val}{Colors.RESET}")
            except ValueError:
                print(f"{Colors.YELLOW}Please enter a valid number{Colors.RESET}")
    
    def ask_string(self, question: str, default: str = "", required: bool = False) -> str:
        while True:
            if default:
                prompt = f"{Colors.CYAN}{question} [{default}]: {Colors.RESET}"
            else:
                prompt = f"{Colors.CYAN}{question}: {Colors.RESET}"
            
            response = input(prompt).strip()
            if not response:
                if default:
                    return default
                elif not required:
                    return ""
                else:
                    print(f"{Colors.YELLOW}This field is required{Colors.RESET}")
            else:
                return response
    
    def ask_file_path(self, question: str, required: bool = False) -> str:
        while True:
            path = self.ask_string(question, required=required)
            if not path and not required:
                return ""
            
            if path and not os.path.exists(path):
                print(f"{Colors.YELLOW}File not found: {path}")
                if self.ask_yes_no("Do you want to try another file?", default=True):
                    continue
                else:
                    return ""
            return path
    
    def ask_target_selection(self) -> dict:
        print(f"\n{Colors.BLUE}{Colors.BOLD}[1] TARGET SELECTION{Colors.RESET}")
        print(f"{Colors.CYAN}How would you like to specify targets?{Colors.RESET}")
        print("1. Single URL")
        print("2. List from file")
        
        while True:
            choice = input(f"{Colors.CYAN}Enter choice [1-2]: {Colors.RESET}").strip()
            if choice == "1":
                url = self.ask_string("Enter target URL", required=True)
                return {"method": "single", "target": url}
            elif choice == "2":
                file_path = self.ask_file_path("Enter path to hosts file", required=True)
                return {"method": "file", "target": file_path}
            else:
                print(f"{Colors.YELLOW}Please enter 1 or 2{Colors.RESET}")
    
    def ask_scan_options(self) -> dict:
        print(f"\n{Colors.BLUE}{Colors.BOLD}[2] SCAN OPTIONS{Colors.RESET}")
        
        options = {}
        options['threads'] = self.ask_number("Number of concurrent threads", default=10, min_val=1, max_val=100)
        options['timeout'] = self.ask_number("Request timeout (seconds)", default=10, min_val=1, max_val=60)
        options['verify_ssl'] = not self.ask_yes_no("Disable SSL verification?", default=False)
        
        # Headers
        headers = []
        print(f"\n{Colors.CYAN}Custom Headers (leave blank when done):{Colors.RESET}")
        while True:
            header = self.ask_string("Header (Format: 'Key: Value')")
            if not header:
                break
            if ":" in header:
                headers.append(header)
            else:
                print(f"{Colors.YELLOW}Header must contain ':'{Colors.RESET}")
        options['headers'] = headers
        
        return options
    
    def ask_detection_options(self) -> dict:
        print(f"\n{Colors.BLUE}{Colors.BOLD}[3] DETECTION OPTIONS{Colors.RESET}")
        
        options = {}
        
        options['safe_check'] = self.ask_yes_no("Use safe side-channel detection (non-intrusive)?", default=True)
        
        if not options['safe_check']:
            options['windows'] = self.ask_yes_no("Use Windows PowerShell payload?", default=False)
            
            options['waf_bypass'] = self.ask_yes_no("Enable WAF bypass?", default=False)
            
            if options['waf_bypass']:
                options['waf_bypass_size'] = self.ask_number("WAF bypass junk data size (KB)", default=128, min_val=1, max_val=1024)
            
            options['vercel_waf_bypass'] = self.ask_yes_no("Use Vercel WAF bypass variant?", default=False)
        
        return options
    
    def ask_path_options(self) -> dict:
        print(f"\n{Colors.BLUE}{Colors.BOLD}[4] PATH OPTIONS{Colors.RESET}")
        
        options = {}
        
        use_custom_paths = self.ask_yes_no("Test custom paths (besides root)?", default=False)
        
        if use_custom_paths:
            print(f"{Colors.CYAN}How would you like to specify paths?{Colors.RESET}")
            print("1. Enter manually")
            print("2. Load from file")
            
            while True:
                choice = input(f"{Colors.CYAN}Enter choice [1-2]: {Colors.RESET}").strip()
                if choice == "1":
                    paths = []
                    print(f"\n{Colors.CYAN}Enter paths (one per line, leave blank when done):{Colors.RESET}")
                    print(f"{Colors.YELLOW}Note: Paths should start with '/'{Colors.RESET}")
                    while True:
                        path = self.ask_string("Path")
                        if not path:
                            break
                        if not path.startswith("/"):
                            path = "/" + path
                        paths.append(path)
                    options['paths'] = paths
                    break
                elif choice == "2":
                    file_path = self.ask_file_path("Enter path to paths file")
                    if file_path:
                        options['path_file'] = file_path
                    break
                else:
                    print(f"{Colors.YELLOW}Please enter 1 or 2{Colors.RESET}")
        
        return options
    
    def ask_output_options(self) -> dict:
        print(f"\n{Colors.BLUE}{Colors.BOLD}[5] OUTPUT OPTIONS{Colors.RESET}")
        
        options = {}
        
        options['save_output'] = self.ask_yes_no("Save results to file?", default=True)
        
        if options['save_output']:
            default_name = "scan_results.json"
            output_file = self.ask_string("Output file name", default=default_name)
            options['output_file'] = output_file
            
            options['save_all'] = self.ask_yes_no("Save all results (not just vulnerable)?", default=False)
        
        options['verbose'] = self.ask_yes_no("Enable verbose output?", default=False)
        options['quiet'] = self.ask_yes_no("Enable quiet mode (only show vulnerable)?", default=False)
        options['color'] = self.ask_yes_no("Enable colored output?", default=True)
        
        return options
    
    def run_scan(self, config: dict):
        print(f"\n{Colors.GREEN}{Colors.BOLD}[*] STARTING SCAN{Colors.RESET}")
        print(f"{Colors.CYAN}Configuration Summary:{Colors.RESET}")
        
        for section, values in config.items():
            if values:
                print(f"  {section.upper()}:")
                for k, v in values.items():
                    print(f"    {k}: {v}")
        
        print(f"\n{Colors.CYAN}{'='*60}{Colors.RESET}")
        
        if config['target']['method'] == 'single':
            hosts = [config['target']['target']]
        else:
            hosts = load_hosts(config['target']['target'])
        
        if not hosts:
            print(f"{Colors.RED}[!] No hosts to scan{Colors.RESET}")
            return
        
        paths = None
        if 'paths' in config.get('path_options', {}):
            paths = config['path_options']['paths']
        elif 'path_file' in config.get('path_options', {}):
            paths = load_paths(config['path_options']['path_file'])
        
        custom_headers = parse_headers(config['scan_options'].get('headers', []))
        
        if not config['output_options'].get('color', True):
            Colors.RED = ""
            Colors.GREEN = ""
            Colors.YELLOW = ""
            Colors.BLUE = ""
            Colors.MAGENTA = ""
            Colors.CYAN = ""
            Colors.WHITE = ""
            Colors.BOLD = ""
            Colors.RESET = ""
        
        if not config['output_options'].get('quiet', False):
            print_banner()
            print(f"{Colors.CYAN}[*] Loaded {len(hosts)} host(s) to scan{Colors.RESET}")
            if paths:
                print(f"{Colors.CYAN}[*] Testing {len(paths)} path(s): {', '.join(paths)}{Colors.RESET}")
            print()
        
        results = []
        vulnerable_count = 0
        error_count = 0
        
        if len(hosts) == 1:
            result = check_vulnerability(
                hosts[0],
                timeout=config['scan_options']['timeout'],
                verify_ssl=config['scan_options']['verify_ssl'],
                custom_headers=custom_headers,
                safe_check=config['detection_options'].get('safe_check', False),
                windows=config['detection_options'].get('windows', False),
                waf_bypass=config['detection_options'].get('waf_bypass', False),
                waf_bypass_size_kb=config['detection_options'].get('waf_bypass_size', 128),
                vercel_waf_bypass=config['detection_options'].get('vercel_waf_bypass', False),
                paths=paths
            )
            results.append(result)
            if not config['output_options'].get('quiet', False) or result["vulnerable"]:
                print_result(result, config['output_options'].get('verbose', False))
            if result["vulnerable"]:
                vulnerable_count = 1
        else:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            from tqdm import tqdm
            
            with ThreadPoolExecutor(max_workers=config['scan_options']['threads']) as executor:
                futures = {
                    executor.submit(
                        check_vulnerability,
                        host,
                        config['scan_options']['timeout'],
                        config['scan_options']['verify_ssl'],
                        custom_headers=custom_headers,
                        safe_check=config['detection_options'].get('safe_check', False),
                        windows=config['detection_options'].get('windows', False),
                        waf_bypass=config['detection_options'].get('waf_bypass', False),
                        waf_bypass_size_kb=config['detection_options'].get('waf_bypass_size', 128),
                        vercel_waf_bypass=config['detection_options'].get('vercel_waf_bypass', False),
                        paths=paths
                    ): host
                    for host in hosts
                }
                
                with tqdm(
                    total=len(hosts),
                    desc=colorize("Scanning", Colors.CYAN),
                    unit="host",
                    ncols=80,
                    disable=config['output_options'].get('quiet', False)
                ) as pbar:
                    for future in as_completed(futures):
                        result = future.result()
                        results.append(result)
                        
                        if result["vulnerable"]:
                            vulnerable_count += 1
                            if not config['output_options'].get('quiet', False):
                                tqdm.write("")
                                print_result(result, config['output_options'].get('verbose', False))
                        elif result["error"]:
                            error_count += 1
                            if not config['output_options'].get('quiet', False) and config['output_options'].get('verbose', False):
                                tqdm.write("")
                                print_result(result, config['output_options'].get('verbose', False))
                        elif not config['output_options'].get('quiet', False) and config['output_options'].get('verbose', False):
                            tqdm.write("")
                            print_result(result, config['output_options'].get('verbose', False))
                        
                        pbar.update(1)
        
        if not config['output_options'].get('quiet', False):
            print()
            print(colorize("=" * 60, Colors.CYAN))
            print(colorize("SCAN SUMMARY", Colors.BOLD))
            print(colorize("=" * 60, Colors.CYAN))
            print(f"  Total hosts scanned: {len(hosts)}")
            
            if vulnerable_count > 0:
                print(f"  {colorize(f'Vulnerable: {vulnerable_count}', Colors.RED + Colors.BOLD)}")
            else:
                print(f"  Vulnerable: {vulnerable_count}")
            
            print(f"  Not vulnerable: {len(hosts) - vulnerable_count - error_count}")
            print(f"  Errors: {error_count}")
            print(colorize("=" * 60, Colors.CYAN))
        
        if config['output_options'].get('save_output', False):
            output_file = config['output_options'].get('output_file', 'scan_results.json')
            save_all = config['output_options'].get('save_all', False)
            save_results(results, output_file, vulnerable_only=not save_all)
            print(f"{Colors.GREEN}[+] Results saved to {output_file}{Colors.RESET}")
        
        if vulnerable_count > 0:
            print(f"\n{Colors.RED}{Colors.BOLD}[!] VULNERABLE HOSTS FOUND!{Colors.RESET}")
            print(f"{Colors.YELLOW}Consider using the Exploit module for further testing.{Colors.RESET}")
        else:
            print(f"\n{Colors.GREEN}{Colors.BOLD}[+] SCAN COMPLETED - No vulnerable hosts found{Colors.RESET}")
        
        input(f"\n{Colors.CYAN}Press Enter to return to main menu...{Colors.RESET}")
    
    def run(self):
        self.print_header()
        
        try:
            config = {}
            
            config['target'] = self.ask_target_selection()
            
            config['scan_options'] = self.ask_scan_options()
            
            config['detection_options'] = self.ask_detection_options()
            
            config['path_options'] = self.ask_path_options()
            
            config['output_options'] = self.ask_output_options()
            
            print(f"\n{Colors.GREEN}{Colors.BOLD}[*] CONFIGURATION COMPLETE{Colors.RESET}")
            print(f"{Colors.CYAN}Review your configuration above.{Colors.RESET}")
            
            if self.ask_yes_no("\nStart scan with this configuration?", default=True):
                self.run_scan(config)
            else:
                print(f"{Colors.YELLOW}Scan cancelled.{Colors.RESET}")
                
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}[!] Scan interrupted{Colors.RESET}")
        except Exception as e:
            print(f"\n{Colors.RED}[ERROR] {str(e)}{Colors.RESET}")


class InteractiveExploit:
    
    def __init__(self):
        self.config = {}
        
    def print_header(self):
        if PYFIGLET_AVAILABLE:
            try:
                fig = pyfiglet.Figlet(font='small', width=60)
                exploit_text = fig.renderText('EXPLOIT')
                
                print(f"\n{Colors.RED}{Colors.BOLD}")
                print("=" * 60)
                print(exploit_text)
                print("=" * 60)
                print(f"{Colors.RESET}")
            except:
                print(f"\n{Colors.RED}{Colors.BOLD}")
                print("=" * 60)
                print("REACT2SHELL EXPLOIT")
                print("=" * 60)
                print(f"{Colors.RESET}")
        else:
            print(f"\n{Colors.RED}{Colors.BOLD}")
            print("=" * 60)
            print("REACT2SHELL EXPLOIT")
            print("=" * 60)
            print(f"{Colors.RESET}")
        
        print(f"{Colors.YELLOW}WARNING: This module executes actual RCE payloads.")
        print(f"Use only on systems you have permission to test.{Colors.RESET}\n")
    
    def ask_yes_no(self, question: str, default: bool = False) -> bool:
        default_str = "Y/n" if default else "y/N"
        while True:
            response = input(f"{Colors.CYAN}{question} [{default_str}]: {Colors.RESET}").strip().lower()
            if not response:
                return default
            if response in ['y', 'yes']:
                return True
            if response in ['n', 'no']:
                return False
            print(f"{Colors.YELLOW}Please enter 'y' or 'n'{Colors.RESET}")
    
    def ask_number(self, question: str, default: int, min_val: int = 1, max_val: int = 100) -> int:
        while True:
            response = input(f"{Colors.CYAN}{question} [{default}]: {Colors.RESET}").strip()
            if not response:
                return default
            try:
                num = int(response)
                if min_val <= num <= max_val:
                    return num
                print(f"{Colors.YELLOW}Please enter a number between {min_val} and {max_val}{Colors.RESET}")
            except ValueError:
                print(f"{Colors.YELLOW}Please enter a valid number{Colors.RESET}")
    
    def ask_string(self, question: str, default: str = "", required: bool = False) -> str:
        while True:
            if default:
                prompt = f"{Colors.CYAN}{question} [{default}]: {Colors.RESET}"
            else:
                prompt = f"{Colors.CYAN}{question}: {Colors.RESET}"
            
            response = input(prompt).strip()
            if not response:
                if default:
                    return default
                elif not required:
                    return ""
                else:
                    print(f"{Colors.YELLOW}This field is required{Colors.RESET}")
            else:
                return response
    
    def ask_target(self) -> str:
        print(f"\n{Colors.BLUE}{Colors.BOLD}[1] TARGET CONFIGURATION{Colors.RESET}")
        target = self.ask_string("Enter target URL (e.g., vulnerable.com)", required=True)
        return target
    
    def ask_payload_options(self) -> dict:
        print(f"\n{Colors.BLUE}{Colors.BOLD}[2] PAYLOAD OPTIONS{Colors.RESET}")
        
        options = {}
        
        options['windows'] = self.ask_yes_no("Use Windows payload? (No = Linux)", default=True)
        options['timeout'] = self.ask_number("Command timeout (seconds)", default=30, min_val=5, max_val=120)
        
        return options
    
    def ask_mode(self) -> dict:
        print(f"\n{Colors.BLUE}{Colors.BOLD}[3] OPERATION MODE{Colors.RESET}")
        print(f"{Colors.CYAN}Select operation mode:{Colors.RESET}")
        print("1. Single command execution")
        print("2. Interactive shell")
        
        while True:
            choice = input(f"{Colors.CYAN}Enter choice [1-2]: {Colors.RESET}").strip()
            if choice == "1":
                command = self.ask_string("Enter command to execute", required=True)
                return {"mode": "single", "command": command}
            elif choice == "2":
                return {"mode": "interactive"}
            else:
                print(f"{Colors.YELLOW}Please enter 1 or 2{Colors.RESET}")
    
    def run_single_command(self, config: dict):
        print(f"\n{Colors.GREEN}{Colors.BOLD}[*] EXECUTING COMMAND{Colors.RESET}")
        print(f"{Colors.CYAN}Target: {config['target']}")
        print(f"Command: {config['mode_config']['command']}")
        print(f"Payload: {'Windows' if config['payload_options']['windows'] else 'Linux'}")
        print(f"{'='*60}{Colors.RESET}\n")
        
        result = exploit(
            config['target'],
            config['mode_config']['command'],
            config['payload_options']['windows'],
            config['payload_options']['timeout']
        )
        
        if result["success"]:
            print(f"{Colors.GREEN}{Colors.BOLD}[+] SUCCESS!{Colors.RESET}")
            print(f"{Colors.CYAN}Status Code: {result['status_code']}{Colors.RESET}")
            print(f"\n{Colors.WHITE}{'='*50}")
            print("COMMAND OUTPUT:")
            print('='*50)
            print(result["output"])
            print('='*50 + f"{Colors.RESET}")
        else:
            print(f"{Colors.RED}{Colors.BOLD}[-] FAILED{Colors.RESET}")
            print(f"{Colors.YELLOW}Error: {result.get('error', 'Unknown error')}{Colors.RESET}")
        
        input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.RESET}")
    
    def run_interactive_shell(self, config: dict):
        print(f"\n{Colors.GREEN}{Colors.BOLD}[*] STARTING INTERACTIVE SHELL{Colors.RESET}")
        print(f"{Colors.CYAN}Target: {config['target']}")
        print(f"Payload: {'Windows' if config['payload_options']['windows'] else 'Linux'}")
        print(f"{Colors.YELLOW}Type 'help' for available commands{Colors.RESET}")
        print(f"{'='*60}{Colors.RESET}\n")
        
        try:
            interactive_shell(
                config['target'],
                config['payload_options']['windows'],
                config['payload_options']['timeout']
            )
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}[*] Shell session ended{Colors.RESET}")
        except Exception as e:
            print(f"\n{Colors.RED}[ERROR] {str(e)}{Colors.RESET}")
        
        input(f"\n{Colors.CYAN}Press Enter to return to main menu...{Colors.RESET}")
    
    def run(self):
        self.print_header()
        
        if not self.ask_yes_no("This module executes RCE payloads. Continue?", default=False):
            print(f"{Colors.YELLOW}Cancelled.{Colors.RESET}")
            return
        
        try:
            config = {}
            
            config['target'] = self.ask_target()
            config['payload_options'] = self.ask_payload_options()
            config['mode_config'] = self.ask_mode()
            
            print(f"\n{Colors.GREEN}{Colors.BOLD}[*] CONFIGURATION COMPLETE{Colors.RESET}")
            print(f"{Colors.CYAN}Review your configuration above.{Colors.RESET}")
            
            if self.ask_yes_no("\nExecute with this configuration?", default=True):
                if config['mode_config']['mode'] == 'single':
                    self.run_single_command(config)
                else:
                    self.run_interactive_shell(config)
            else:
                print(f"{Colors.YELLOW}Cancelled.{Colors.RESET}")
                
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}[!] Operation cancelled{Colors.RESET}")
        except Exception as e:
            print(f"\n{Colors.RED}[ERROR] {str(e)}{Colors.RESET}")


def main():
    menu = MainMenu()
    
    scanner = InteractiveScanner() if SCANNER_AVAILABLE else None
    exploit_module = InteractiveExploit() if EXPLOIT_AVAILABLE else None
    
    while True:
        try:
            menu.run()
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}Exiting...{Colors.RESET}")
            sys.exit(0)
        except Exception as e:
            print(f"\n{Colors.RED}Unexpected error: {str(e)}{Colors.RESET}")
            print(f"{Colors.YELLOW}Returning to main menu...{Colors.RESET}")


def MainMenu_run_scanner(self):
    scanner = InteractiveScanner()
    scanner.run()

def MainMenu_run_exploit(self):
    exploit_module = InteractiveExploit()
    exploit_module.run()

MainMenu.run_scanner = MainMenu_run_scanner
MainMenu.run_exploit = MainMenu_run_exploit

if __name__ == "__main__":
    main()